# Using This Specification
<span class="draft-badge">
  TROV 0.1 DRAFT</span>

*This document is a draft and subject to revision.
Please [submit feedback or report issues](https://github.com/transparency-certified/trace-specification/issues/new?title=using-this-specification.md:%20).*

How you use this Specification depends on what you are doing. Find your case below.

**Interpreting TROs you receive.** The [TRO Declaration Format](tro-declaration-format.md) describes the structure of a TRO declaration, and the [TROV Vocabulary Reference](trov-vocabulary.md) what its terms mean. [TRO Packages](tro-packages.md) explains how to verify a TRO's signature. Check a TRO with [tro-checks](https://github.com/transparency-certified/tro-checks) before relying on it.

**Building a TRS on tro-utils.** Start from the [tro-utils](https://github.com/transparency-certified/tro-utils) documentation. The [TRO Declaration Format](tro-declaration-format.md) and the [TROV Extension Guide](trov-extension-guide.md) cover what tro-utils leaves to you, such as custom terms. Check the declarations your TRS writes with [tro-checks](https://github.com/transparency-certified/tro-checks).

**Building a TRS from scratch.** Start from the TRO Declaration Format's [Complete Example](tro-declaration-format.md#complete-example), then its field tables and the [TROV Vocabulary Reference](trov-vocabulary.md). [TRO Packages](tro-packages.md) covers signing and packaging, and the [TROV Extension Guide](trov-extension-guide.md) covers custom terms. Check every kind of declaration your TRS writes with [tro-checks](https://github.com/transparency-certified/tro-checks).

**Building tools that ingest or analyze TROs.** [TRO Declaration Design](tro-declaration-design.md) explains how one file serves both JSON and RDF tools; then read the [TRO Declaration Format](tro-declaration-format.md) and the [TROV Vocabulary Reference](trov-vocabulary.md). If you load TROs into an RDF store, see the note on `trov.ttl` [below](#sources-and-their-authority). Use [tro-checks](https://github.com/transparency-certified/tro-checks) to decide which TROs your tool accepts.

**Archiving and serving TROs at a data repository.** [TRO Declaration Design](tro-declaration-design.md) describes what a repository can do with TROs using JSON or RDF tools, and [TRO Packages](tro-packages.md) what a package contains. Check TROs with [tro-checks](https://github.com/transparency-certified/tro-checks) when you ingest them.

(sources-and-their-authority)=
## Sources and their authority

[tro-checks](https://github.com/transparency-certified/tro-checks) is the practical authority on what TRACE requires of a TRO declaration, because it can be precise and exhaustive in a way natural language cannot. This Specification describes what tro-checks enforces, and why. Until TROV 0.1 is released, it is a working draft and can be out of date or wrong in places; where it disagrees with tro-checks, follow tro-checks, using the version that matches the text you are reading: `trace-main` for the development version, or the version named for a released Specification.

For development versions of TROV, [`trov.ttl`](https://github.com/transparency-certified/trov/blob/main/0.1/trov.ttl) can be expected to be an incomplete enumeration of TROV terms: a term missing from it may still be valid. Moreover, for development and release versions alike, you can never depend on it alone to learn how to use TROV. It defines terms, not how a TRO declaration uses them.

Each release of TROV will come with a version of tro-checks, this Specification and `trov.ttl` that agree with one another.
