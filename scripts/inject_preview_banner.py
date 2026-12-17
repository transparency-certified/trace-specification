#!/usr/bin/env python3
"""Bake a dismissable "preview build" banner into the built HTML.

Used only for builds published somewhere other than the live site (the
Cloudflare Pages PR previews). The MyST book-theme has no hook for custom
``<head>`` content, and a CSS-only banner cannot be dismissed, so the CSS and
JS are inserted after ``jupyter-book build --html``, before the preview is
deployed. Everything is inlined; nothing is fetched at runtime.

Usage::

    python scripts/inject_preview_banner.py "2026-12-06 16:40 UTC" \\
        [--pr-url URL --pr-number N] [--html-dir _build/html]

With ``--pr-url`` the banner links back to the pull request this preview was
built from.

Re-running over an already-injected tree is a no-op. To check locally::

    jupyter-book build --html
    python scripts/inject_preview_banner.py "$(date -u '+%Y-%m-%d %H:%M UTC')"
    python -m http.server -d _build/html 8000

(``myst start`` does not run the injector.)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

MARKER = "trace-preview-banner-style"
HEAD_CLOSE = re.compile(r"</head\s*>", re.IGNORECASE)

# Height of the theme's sticky page header (`h-[60px]`, `top:60px` on the
# sidebar and outline panels).
HEADER_H = "60px"

# The banner is `position: fixed`, so what the theme pins to the top of the
# viewport moves down by its height. These selectors are the coupling to the
# book-theme's markup; if a theme upgrade renames them the banner still shows
# and stays dismissable, it just overlaps the header again.
#
#   body > div.sticky.top-0          -- the page header
#   .xl\:article-grid.fixed          -- the table-of-contents sidebar
#   .lg\:col-margin-right            -- the in-page outline
LAYOUT_CSS = f"""
html.trace-banner-open body {{
  padding-top: var(--trace-banner-h, 0px);
}}
html.trace-banner-open body > div.sticky.top-0 {{
  top: var(--trace-banner-h, 0px) !important;
}}
html.trace-banner-open .xl\\:article-grid.fixed,
html.trace-banner-open .lg\\:col-margin-right {{
  top: calc({HEADER_H} + var(--trace-banner-h, 0px)) !important;
}}
"""

BANNER_CSS = """
#trace-banner {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 40;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-wrap: wrap;
  padding: 0.55rem 2.75rem;
  background: #0b5cad;
  color: #fff;
  font-size: 0.9rem;
  line-height: 1.4;
  text-align: center;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.3);
}
#trace-banner p {
  margin: 0;
}
#trace-banner a {
  margin-left: 0.75rem;
  color: inherit;
  font-weight: 600;
  text-decoration: underline;
}
#trace-banner button {
  position: absolute;
  top: 50%;
  right: 0.35rem;
  transform: translateY(-50%);
  padding: 0.1rem 0.45rem;
  border: 0;
  border-radius: 4px;
  background: none;
  color: inherit;
  font-size: 1.4rem;
  line-height: 1;
  cursor: pointer;
}
#trace-banner button:hover {
  background: rgba(0, 0, 0, 0.15);
}
#trace-banner button:focus-visible {
  outline: 3px solid currentColor;
  outline-offset: 1px;
}
"""

BANNER_JS = """
(function () {
  var cfg = __CFG__;
  var KEY = "trace:preview-banner-dismissed";

  try {
    if (window.localStorage.getItem(KEY) === cfg.id) return;
  } catch (e) {
    /* storage blocked: show the banner, just do not remember the dismissal */
  }

  var root = document.documentElement;
  var bar = null;
  var pending = false;

  function measure() {
    pending = false;
    root.style.setProperty("--trace-banner-h", bar.offsetHeight + "px");
    root.style.scrollPaddingTop = bar.offsetHeight + __HEADER_H__ + "px";
  }

  function queueMeasure() {
    if (pending) return;
    pending = true;
    window.requestAnimationFrame(measure);
  }

  function dismiss() {
    try {
      window.localStorage.setItem(KEY, cfg.id);
    } catch (e) {
      /* ignore */
    }
    window.removeEventListener("resize", queueMeasure);
    root.classList.remove("trace-banner-open");
    root.style.removeProperty("--trace-banner-h");
    root.style.scrollPaddingTop = __HEADER_H__ + "px";
    if (bar && bar.parentNode) bar.parentNode.removeChild(bar);
  }

  function mount() {
    if (document.getElementById("trace-banner")) return;

    bar = document.createElement("div");
    bar.id = "trace-banner";
    bar.setAttribute("role", "region");
    bar.setAttribute("aria-label", "Preview notice");

    var text = document.createElement("p");
    text.textContent = cfg.message;
    bar.appendChild(text);

    if (cfg.link) {
      var link = document.createElement("a");
      link.href = cfg.link;
      link.textContent = cfg.link_text;
      bar.appendChild(link);
    }

    var close = document.createElement("button");
    close.type = "button";
    close.setAttribute("aria-label", "Dismiss notice");
    close.textContent = "\\u00d7";
    close.addEventListener("click", dismiss);
    bar.appendChild(close);

    document.body.appendChild(bar);
    root.classList.add("trace-banner-open");
    measure();
    window.addEventListener("resize", queueMeasure);
  }

  // The theme is a hydrated React app that owns `document`, so mount only once
  // hydration is done; an earlier extra <body> child would show in a hydration
  // diff.
  if (document.readyState === "complete") mount();
  else window.addEventListener("load", mount);
})();
"""


def build_snippet(built_at: str, pr_url: str = "", pr_number: str = "") -> str:
    """Render the <style> + <script> pair injected into every page's <head>."""
    message = f"Preview build ({built_at}) -- this is not the live site."
    # The id is derived from the message, so each fresh preview shows the
    # banner again even to readers who dismissed an earlier one.
    link_text = f"View pull request #{pr_number}" if pr_number else "View pull request"
    payload = {
        "id": hashlib.sha256(message.encode()).hexdigest()[:12],
        "message": message,
        "link": pr_url,
        "link_text": link_text if pr_url else "",
    }
    # `<` escaped so the payload can never terminate the <script> element.
    as_json = json.dumps(payload, sort_keys=True).replace("<", "\\u003c")
    script = BANNER_JS.replace("__CFG__", as_json).replace(
        "__HEADER_H__", HEADER_H.removesuffix("px")
    )
    return (
        f'<style id="{MARKER}">{LAYOUT_CSS}{BANNER_CSS}</style>'
        f"<script>{script}</script>"
    )


def inject(html_dir: Path, snippet: str) -> int:
    """Insert ``snippet`` before ``</head>`` of every page not already carrying it."""
    pages = sorted(html_dir.rglob("*.html"))
    if not pages:
        sys.exit(f"{html_dir}: no HTML files found -- was the site built?")

    touched = 0
    for page in pages:
        text = page.read_text(encoding="utf-8")
        if MARKER in text:
            continue
        # Callable replacement: the snippet contains backslash escapes that
        # re would otherwise try to interpret as template references.
        new_text, count = HEAD_CLOSE.subn(
            lambda match: snippet + match.group(0), text, count=1
        )
        if not count:
            print(f"  skipped (no </head>): {page.relative_to(html_dir)}")
            continue
        page.write_text(new_text, encoding="utf-8")
        touched += 1
    return touched


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("built_at", help="build time to show in the banner")
    parser.add_argument("--pr-url", default="", help="link the banner to this pull request")
    parser.add_argument("--pr-number", default="", help="pull request number, for the link text")
    parser.add_argument("--html-dir", type=Path, default=Path("_build/html"))
    args = parser.parse_args()

    touched = inject(args.html_dir, build_snippet(args.built_at.strip(), args.pr_url.strip(), args.pr_number.strip()))
    print(f"Injected preview banner into {touched} page(s) under {args.html_dir}.")


if __name__ == "__main__":
    main()
