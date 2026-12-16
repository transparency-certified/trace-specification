# TROV Versioning Strategy and Roadmap
<span class="draft-badge">
  DRAFT</span>

*This document is a draft and subject to revision.
Please [submit feedback or report issues](https://github.com/transparency-certified/trace-specification/issues/new?title=trov-versioning-and-roadmap.md:%20).*

How TROV versions are numbered, what stability each version provides, what 1.0 is expected to have, and which changes count as breaking.

| Document Section | Description |
|---------|-------------|
| [Design Goals](#design-goals) | Design goals governing TROV's evolution |
| [Version Numbering](#version-numbering) | Pre-1.0 vs post-1.0 stability and namespace URIs |
| [Toward 1.0](#toward-1-0) | What 1.0 is expected to have |
| [Breaking vs Non-Breaking Changes](#breaking-vs-non-breaking-changes) | Classification table for post-1.0 changes |
| [Extensibility](#extensibility-adopter-specific-terms) | Describing system-specific details that TROV does not define |

For the vocabulary terms themselves, see the [TROV Vocabulary Reference](trov-vocabulary.md). For the JSON-LD document format, see [TRO Declaration Format](tro-declaration-format.md). For adding institution-specific metadata to TRO declarations, see the [TROV Extension Guide](trov-extension-guide.md).

---

(design-goals)=
## Design Goals

1. **Grounded in practice.** TROV addresses transparency problems faced by real organizations, describes capabilities systems can feasibly implement, and answers verification questions reviewers commonly ask.

2. **Two perspectives, one vocabulary.** TRO declarations are simultaneously valid JSON and valid RDF. Both perspectives remain first-class across versions. (See [TRO Declaration Design](tro-declaration-design.md).)

3. **Stability for adopters.** Every version is identifiable. Breaking changes are explicit, and after 1.0 rare.

4. **Extensibility without conflict.** Adopters include institution-specific metadata in TRO declarations using their own namespaces. Broadly applicable extensions may be standardized in future TROV versions. (See [Extensibility](#extensibility-adopter-specific-terms) for details.)

5. **Low barrier to adoption.** Any community producing computational research artifacts can benefit from TROV.

---

(version-numbering)=
## Version Numbering

TROV uses **semantic versioning** with different stability guarantees before and after 1.0.

### Pre-1.0 (Evolving)

Pre-1.0 versions (0.1, 0.2, and so on) may include breaking changes: terms renamed, removed, or given incompatible meanings. Each 0.x version receives its own namespace URI, and its documentation as released remains available in its release archive.

### Post-1.0 (Stable)

Once 1.0 is released, the standard semantic versioning rules apply:

- **MAJOR** (e.g. 1.0 → 2.0): Breaking changes: terms removed, renamed, or given incompatible semantics. Existing valid TRO declarations may no longer validate against the latest version. New namespace URI.
- **MINOR** (e.g. 1.0 → 1.1): Add-only: new capability types, new attribute types, new optional properties. No terms removed, renamed, or redefined. Existing TRO declarations remain valid against the new version. Same namespace URI.
- **No patch versions.** Description clarifications and typo fixes in vocabulary files are editorial changes that can be made without changing the version number.

(version-lifecycle)=
### Version Lifecycle

Each version passes through a simple lifecycle:

| Status | Meaning |
|--------|---------|
| **Draft** | Under active development. The namespace URI works and adopters can build against it, but terms may still change before release. |
| **Released** | The terms defined in this version will not be removed, renamed, or redefined. After 1.0, later minor versions may add terms at the same namespace URI. |
| **Superseded** | A newer version has been released. This version's files remain available at their URLs, and its documentation in its release archive. The newer version's documentation includes guidance on migrating to it. |

The namespace URI stays the same across these states: `trov/0.2#` is `trov/0.2#` whether the version is draft or released. Adopters do not need to change their `@context` on release day.

When a version is released, the repositories are tagged, and the Specification's release includes an archive of its documentation representing a permanent record of the Specification as it stood at that version.

### Namespace URIs

Every TROV version has a unique namespace URI, the URL that the `trov` prefix stands for in a TRO declaration, which enables identically named terms in different versions to have distinct meanings. Before 1.0, each version gets its own namespace URI, because minor versions may change what existing terms mean; from 1.0 on, minor versions share the namespace URI of their major version, because they will not change what existing terms mean.

| Version | Namespace URI | Status |
|---------|--------------|--------|
| _(pre-release)_ | `https://w3id.org/trace/2023/05/trov#` | Frozen. See the [Pre-Release Vocabulary Reference](trov-prerelease.md). |
| 0.1 | `https://w3id.org/trace/trov/0.1#` | Previous version. |
| 0.2 | `https://w3id.org/trace/trov/0.2#` | Current draft, described by this Specification. |
| 0.3, 0.4, ... | `https://w3id.org/trace/trov/0.3#`, ... | Future pre-1.0 versions. |
| 1.0 | `https://w3id.org/trace/trov/1#` | Planned. |
| 1.1, 1.2, ... | `https://w3id.org/trace/trov/1#` | Future minor versions share the major-version namespace. |
| 2.0 | `https://w3id.org/trace/trov/2#` | No current plans. |

The files published for each version remain available at their URLs indefinitely.

---

(toward-1-0)=
## Toward 1.0

TROV 1.0 will be the first stable release. It is expected to have:

- **Stable terms:** the expectation that no term will be removed, renamed or given a new meaning within 1.x.
- **Resolvable terms:** term URLs that resolve through w3id.org to HTML for browsers and to Turtle or JSON-LD for RDF tools.
- **Verifiable signatures:** signing mechanisms that enable any verifier to confirm who signed a TRO declaration, with GPG and X.509/CMS supported at minimum.
- **Packaging independence:** support for any package layout that bundles a TRO declaration with its signature files and its computational artifacts.
- **Complete checks:** tools that check that a TRO declaration satisfies every requirement set by the Specification.
- **Readable reports:** tools for creating human-readable reports from TRO declarations.
- **Implementer documentation:** sufficient documentation to enable anyone to independently build tools to create or work with TROs.

The 0.x versions before 1.0 add to these incrementally, and any of them may still change what existing terms mean.

---

(breaking-vs-non-breaking-changes)=
## Breaking vs Non-Breaking Changes

The following table describes how changes are classified **after 1.0** (pre-1.0, any of these changes may occur in any 0.x release).

| Change | Breaking? | Post-1.0 version bump |
|--------|-----------|----------------------|
| Change the description of an existing term | No | None |
| Add a new optional property | No | Minor |
| Add a new capability type | No | Minor |
| Add a new TRP or TRO attribute type | No | Minor |
| Rename a property or class | **Yes** | Major |
| Remove a property or class | **Yes** | Major |
| Change a property from optional to required | **Yes** | Major |
| Change the semantics of an existing term | **Yes** | Major |
| Add a new required property | **Yes** | Major |
| Restrict the values a property allows | **Yes** | Major |

---

(extensibility-adopter-specific-terms)=
## Extensibility: Adopter-Specific Terms

Adopters can describe system-specific details with terms of their own, under a prefix of their own. Such terms cannot collide with TROV terms in any version, and a term that proves broadly useful can be proposed for inclusion in a future version. For how to define and use them, see the [TROV Extension Guide](trov-extension-guide.md).

---

## History

| Date | Change |
|------|--------|
| 2026-12-15 | Rewrote for TROV 0.2: version lifecycle, namespace URIs, and what 1.0 is expected to have; removed the dated roadmap and repository details. |
| 2026-03-26 | Updated terminology from "Named Individuals" to "Predefined Values". |
| 2026-02-19 | Initial publication. |

