# TROV Vocabulary Reference
<span class="draft-badge">
  TROV 0.2 DRAFT</span>

*This document is a draft and subject to revision.
Please [submit feedback or report issues](https://github.com/transparency-certified/trace-specification/issues/new?title=trov-vocabulary.md:%20).*

Term reference for the Transparent Research Object Vocabulary (TROV). Lists every class, property, and predefined value in the current draft, with descriptions and cardinality constraints.

| Document Section | Description |
|---------|-------------|
| [Vocabulary Metadata](#vocabulary-metadata) | Namespace, version, status, and license |
| [Classes](#classes) | Core entities: TRO, TRS, TRP, artifacts, compositions, arrangements |
| [Properties](#properties) | Relationships between entities: linking TROs to TRSs, TRPs, arrangements, etc. |
| [TRS Capability Types](#predefined-values-trs-capability-types) | What a TRS can do (e.g. provide internet isolation) |
| [TRP Attribute Types](#predefined-values-trp-attribute-types) | Transparency claims about a specific performance |
| [TRO Attribute Types](#predefined-values-tro-attribute-types) | Transparency claims about a TRO as a whole |
| [Cardinality Constraints](#cardinality-constraints) | Required vs optional properties and their multiplicities |
| [External Vocabularies](#external-vocabularies-used) | RDF, RDFS, and schema.org terms used alongside TROV |
| [Notes](#trov-vocab-notes) | JSON-LD context, design rationale, relationship to pre-release |

For the conceptual background motivating this vocabulary, see the [TRACE Conceptual Model](conceptual-model.md). For the JSON-LD format used to express TRO declarations, see [TRO Declaration Format](tro-declaration-format.md). For the design rationale behind the JSON-LD format, see [TRO Declaration Design](tro-declaration-design.md).

---

(vocabulary-metadata)=
## Vocabulary Metadata

| | |
|---|---|
| **Namespace** | `https://w3id.org/trace/trov/0.2#` |
| **Prefix** | `trov:` |
| **Version** | 0.2 (Draft) |
| **License** | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| **Publisher** | [TRACE Project](https://transparency-certified.github.io/) |
| **Status** | Draft. See [Version Lifecycle](trov-versioning-and-roadmap.md#version-lifecycle). |

---

(classes)=
## Classes

### Core Entities

| Class | Description |
|-------|-------------|
| `trov:TrustedResearchElement` | Common base class for TRSs, TRPs, and TROs. |
| `trov:TransparentResearchObject` | A set of research artifacts produced by one or more TRPs and signed by the assembling TRS. Subclass of `TrustedResearchElement`. |
| `trov:TrustedResearchSystem` | A system that performs TRPs and assembles TROs. Subclass of `TrustedResearchElement`. |
| `trov:TrustedResearchPerformance` | A supervised unit of work conducted by a TRS. The centerpiece of the TRACE conceptual model. Subclass of `TrustedResearchElement`. |
| `trov:TimeStampingAuthority` | An RFC 3161 timestamping authority trusted by a TRS. Subclass of `TrustedResearchElement`. |

### Artifacts and Compositions

| Class | Description |
|-------|-------------|
| `trov:ArtifactCollection` | Base class for collections of one or more artifacts. |
| `trov:ArtifactComposition` | The set of all digital artifacts described by a TRO, identified by a composition fingerprint. Subclass of `ArtifactCollection`. |
| `trov:ResearchArtifact` | A digital object (file, dataset, or bitstream), with a hash of its content. |
| `trov:CompositionFingerprint` | A hash computed over the sorted hashes of all artifacts in a composition. Enables identifying TROs that describe the same set of artifacts. |

### Arrangements and Locations

| Class | Description |
|-------|-------------|
| `trov:ArtifactArrangement` | A named collection of artifact locations. Performances access and contribute to arrangements. |
| `trov:ArtifactLocation` | The placement of a specific artifact within an arrangement. Links one artifact to one resource path. |
| `trov:ArrangementBinding` | Binds an arrangement to a TRP at a specific path. Used when a TRP accesses or contributes to an arrangement at a particular location. |

### The Warrant Chain: Attributes and Capabilities

The warrant chain is TROV's mechanism for accountability. When transparency claims are made about a TRO, the warrant chain records who is responsible for them. Each arrow below is a `trov:warrantedBy` link, from a claim to what warrants it.

A transparency claim about a performance is warranted by a capability of the TRS:

```
TRP attribute ───[trov:warrantedBy]───→ TRS capability
```

A transparency claim about the TRO as a whole may be warranted directly by a capability of the TRS:

```
TRO attribute ───[trov:warrantedBy]───→ TRS capability
```

Or it may be warranted by claims about the TRO's performances, which are in turn warranted by capabilities of the TRS:

```
TRO attribute ───[trov:warrantedBy]───→ TRP attribute ───[trov:warrantedBy]───→ TRS capability
```

| Class | Description |
|-------|-------------|
| `trov:TREAttribute` | Base class for attributes of a TRS, TRP, or TRO. |
| `trov:TRSAttribute` | An attribute of a TRS. Subclass of `TREAttribute`. |
| `trov:TRSCapability` | A declared ability of a TRS to enforce a specific transparency condition. Subclass of `TRSAttribute`. |
| `trov:TRSCapabilityType` | The superclass of custom capability types, declared with `trov:customTerm`. Subclass of `TRSCapability`. |
| `trov:TRSPolicy` | A TRS-level assertion about a capability. Subclass of `TRSCapability`. Under redesign. |
| `trov:TRPAttribute` | A transparency claim about the conditions under which a specific TRP was conducted. Subclass of `TREAttribute`. |
| `trov:TRPAttributeType` | The superclass of custom TRP attribute types, declared with `trov:customTerm`. Subclass of `TRPAttribute`. |
| `trov:TROAttribute` | A transparency claim about a TRO as a whole, warranted by TRS capabilities, directly or through attributes of its TRPs. Subclass of `TREAttribute`. |

### Operating Procedures

| Class | Description |
|-------|-------------|
| `trov:OperatingProcedure` | A procedure a TRS declares, which a TRP can refer to as the procedure it followed. |

---

(properties)=
## Properties

### TRO Properties

| Property | Domain | Range | Description |
|----------|--------|-------|-------------|
| `trov:vocabularyVersion` | `TransparentResearchObject` | Literal (string) | The TROV vocabulary version this declaration conforms to (e.g. `"0.2"`), matching the version in the `trov` prefix. |
| `trov:wasAssembledBy` | `TransparentResearchObject` | `TrustedResearchSystem` | Links a TRO to the TRS that produced and signed it. |
| `trov:signingMechanism` | `TransparentResearchObject` | `trov:GPGSigning` or `trov:X509CMSSigning` | The mechanism employed to sign the TRO declaration. |
| `trov:createdWith` | `TransparentResearchObject` | `schema:SoftwareApplication` | The software that generated this TRO declaration (optional). |
| `trov:wasTimestampedBy` | `TransparentResearchObject` | `TimeStampingAuthority` | Links a TRO to a TSA that timestamped the TRS signature. |
| `trov:hasComposition` | `TransparentResearchObject` | `ArtifactComposition` | Links a TRO to the composition of artifacts it describes. |
| `trov:hasArrangement` | `TransparentResearchObject` | `ArtifactArrangement` | Links a TRO to an artifact arrangement it describes. |
| `trov:hasPerformance` | `TransparentResearchObject` | `TrustedResearchPerformance` | Links a TRO to a TRP it describes. |
| `trov:hasAttribute` | `TransparentResearchObject` | `TROAttribute` | Links a TRO to a transparency attribute asserted for it. |

### TRS Properties

| Property | Domain | Range | Description |
|----------|--------|-------|-------------|
| `trov:hasCapability` | `TrustedResearchSystem` | `TRSCapability` | Links a TRS to a capability it declares. |
| `trov:publicKey` | `TrustedResearchSystem` | Literal | The TRS's public key (optional). Required for GPG signing (binds the key to the signed declaration content). Not needed for X.509/CMS (the certificate chain is in the `.p7s` file). |
| `trov:customTerm` | `TrustedResearchSystem` | Resource | Declares a custom term that extends a TROV class. Each value is a resource with an `rdfs:subClassOf` triple connecting it to `trov:TRSCapabilityType` (for a capability) or `trov:TRPAttributeType` (for a performance attribute). See [TROV Extension Guide](trov-extension-guide.md#declaring-custom-types-in-the-declaration). |
| `trov:hasOperatingProcedure` | `TrustedResearchSystem` | `OperatingProcedure` | Links a TRS to an operating procedure it declares. |

### TRP Properties

| Property | Domain | Range | Description |
|----------|--------|-------|-------------|
| `trov:wasConductedBy` | `TrustedResearchPerformance` | `TrustedResearchSystem` | Links a TRP to the TRS that conducted it. |
| `trov:accessedArrangement` | `TrustedResearchPerformance` | `ArrangementBinding` | Links a TRP to an arrangement it read from, via an `ArrangementBinding` with an optional `trov:boundTo` path. |
| `trov:contributedToArrangement` | `TrustedResearchPerformance` | `ArrangementBinding` | Links a TRP to an arrangement it wrote to, via an `ArrangementBinding` with an optional `trov:boundTo` path. |
| `trov:arrangement` | `ArrangementBinding` | `ArtifactArrangement` | Links a binding to the arrangement it binds. |
| `trov:boundTo` | `ArrangementBinding` | Literal (string) | Where the arrangement was accessible to the TRP (optional). Relative paths in the arrangement resolve against this. |
| `trov:hasPerformanceAttribute` | `TrustedResearchPerformance` | `TRPAttribute` | Links a TRP to a transparency attribute claimed for it. |
| `trov:startedAtTime` | `TrustedResearchPerformance` | Literal (ISO 8601 string) | When the performance began, in the form given in the [TRO Declaration Format](tro-declaration-format.md). |
| `trov:endedAtTime` | `TrustedResearchPerformance` | Literal (ISO 8601 string) | When the performance ended, in the form given in the [TRO Declaration Format](tro-declaration-format.md). |
| `trov:procedure` | `TrustedResearchPerformance` | `OperatingProcedure` | Links a TRP to the TRS's operating procedure it followed. |
| `trov:command` | `TrustedResearchPerformance` | Literal (string) | The command that started the TRP, as one string. |

### Composition and Artifact Properties

| Property | Domain | Range | Description |
|----------|--------|-------|-------------|
| `trov:hasArtifact` | `ArtifactComposition` | `ResearchArtifact` | Links a composition to an artifact it contains. |
| `trov:hasFingerprint` | `ArtifactComposition` | `CompositionFingerprint` | Links a composition to its fingerprint. |
| `trov:hash` | `ResearchArtifact` or `CompositionFingerprint` | Object or array of objects | One or more hashes of an artifact's contents or of a composition's sorted artifact hash values. Each object contains `trov:hashAlgorithm` and `trov:hashValue`. |
| `trov:hashAlgorithm` | — | Literal (string) | The algorithm used to compute the hash (e.g. `"sha256"`). The algorithms currently permitted, with the number of hexadecimal digits each produces in parentheses, are `"sha256"` (64), `"sha384"` (96), `"sha512"` (128), `"sha3-256"` (64), `"sha3-384"` (96), `"sha3-512"` (128), `"blake2b"` (128), `"blake2s"` (64), `"blake3"` (64) and `"hmac-sha256"` (64). |
| `trov:hashValue` | — | Literal (string) | The computed hash value, in lowercase hexadecimal. |
| `trov:hashKeyId` | — | Literal (string) | A name for the secret key used to compute a keyed hash. Currently permitted only when the `trov:hashAlgorithm` is `"hmac-sha256"`. |
| `trov:mimeType` | `ResearchArtifact` | Literal (string) | The MIME type of an artifact, without parameters (e.g. `"text/csv"`). |

### Arrangement and Location Properties

| Property | Domain | Range | Description |
|----------|--------|-------|-------------|
| `trov:hasArtifactLocation` | `ArtifactArrangement` | `ArtifactLocation` | Links an arrangement to one of its artifact locations. |
| `trov:artifact` | `ArtifactLocation` | `ResearchArtifact` | Links a location to the artifact placed there. |
| `trov:path` | `ArtifactLocation` | Literal (string: file path, URI, or other locator) | The resource path for the artifact within this arrangement. |

### Warrant Chain Properties

| Property | Domain | Range | Description |
|----------|--------|-------|-------------|
| `trov:warrantedBy` | `TRPAttribute` | `TRSCapability` | Links a performance attribute to the TRS capability that justifies it. |
| `trov:warrantedBy` | `TROAttribute` | `TRSCapability` or `TRPAttribute` | Links a TRO attribute to the capability or performance attribute that justifies it. |

---

(predefined-values-trs-capability-types)=
## Predefined Values: TRS Capability Types

The following capability types are currently defined. This list is designed to grow as new transparency conditions are identified by the research community.

| Capability | Parent | Description |
|------------|--------|-------------|
| `trov:CanProvideInternetIsolation` | `TRSCapability` | The TRS can prevent Internet access during a TRP. |
| `trov:CanRecordInternetAccess` | `TRSCapability` | The TRS can record all Internet accesses made during a TRP. |
| `trov:CanIsolateEnvironment` | `TRSCapability` | The TRS can prevent code from accessing anything on the host computer outside the environment it is run in. |
| `trov:CanPreventAuthorIntervention` | `TRSCapability` | The TRS can prevent author intervention during a TRP (e.g., fully automated execution). |
| `trov:CanExcludeInputs` | `TRSCapability` | The TRS can exclude input data from a TRO package. |
| `trov:CanExcludeOutputs` | `TRSCapability` | The TRS can exclude outputs from a TRO package. |
| `trov:CanEnsureInputDataIncludedInTROPackage` | `TRSCapability` | The TRS can ensure that the TRO package contains all input data used by the computations the TRO describes. |
| `trov:CanRequireInputDataLocalBeforeRun` | `TRSCapability` | The TRS can require that all data used by a TRP is present on the TRS before the TRP starts. |
| `trov:CanEnsureInputDataPersistsAfterRun` | `TRSCapability` | The TRS can keep all input data for the computations described by a TRO after they finish. |
| `trov:CanEnsureOutputDataIncludedInTROPackage` | `TRSCapability` | The TRS can ensure that the TRO package contains all outputs of the computations the TRO describes. |
| `trov:CanEnsureCodeIncludedInTROPackage` | `TRSCapability` | The TRS can ensure that the TRO package contains all code run by the computations the TRO describes, other than installed software. |
| `trov:CanRecordSoftwareEnvironment` | `TRSCapability` | The TRS can record a full description of the software environment code is run in. |
| `trov:CanEnforceCapabilitiesTechnically` | `TRSCapability` | The TRS can enforce all of its declared capabilities by software or system configuration. |

---

(predefined-values-trp-attribute-types)=
## Predefined Values: TRP Attribute Types

| Attribute | Parent | Warranted By | Description |
|-----------|--------|--------------|-------------|
| `trov:InternetIsolation` | `TRPAttribute` | `trov:CanProvideInternetIsolation` | The TRP was conducted without Internet access. |
| `trov:InternetAccessRecording` | `TRPAttribute` | `trov:CanRecordInternetAccess` | All Internet accesses during the TRP were recorded. |
| `trov:EnvironmentIsolation` | `TRPAttribute` | `trov:CanIsolateEnvironment` | The code could not access anything on the host computer outside the environment it was run in. |
| `trov:NonInteractiveExecution` | `TRPAttribute` | `trov:CanPreventAuthorIntervention` | The TRP was conducted without author intervention. |
| `trov:RequiredInputDataLocalBeforeRun` | `TRPAttribute` | `trov:CanRequireInputDataLocalBeforeRun` | All data used by the TRP was present on the TRS before the TRP started. |
| `trov:SoftwareEnvironmentRecorded` | `TRPAttribute` | `trov:CanRecordSoftwareEnvironment` | A full description of the software environment the code was run in was recorded. |
| `trov:CapabilitiesTechnicallyEnforced` | `TRPAttribute` | `trov:CanEnforceCapabilitiesTechnically` | The conditions claimed for the TRP were enforced by software or system configuration. |

---

(predefined-values-tro-attribute-types)=
## Predefined Values: TRO Attribute Types

| Attribute | Parent | Warranted By | Description |
|-----------|--------|--------------|-------------|
| `trov:IdentifiesAllInputData` | `TROAttribute` | _(TRP attributes)_ | The TRO identifies all input data used by the computations it describes. |
| `trov:InputDataPersistedAfterRun` | `TROAttribute` | `trov:CanEnsureInputDataPersistsAfterRun` | The TRS kept all input data for the computations described by the TRO after they finished. |
| `trov:AllInputDataIncludedInTROPackage` | `TROAttribute` | `trov:CanEnsureInputDataIncludedInTROPackage` | The TRO package contains all input data used by the computations the TRO describes. |
| `trov:OutputDataIncludedInTROPackage` | `TROAttribute` | `trov:CanEnsureOutputDataIncludedInTROPackage` | The TRO package contains all outputs of the computations the TRO describes. |
| `trov:CodeIncludedInTROPackage` | `TROAttribute` | `trov:CanEnsureCodeIncludedInTROPackage` | The TRO package contains all code run by the computations the TRO describes, other than installed software. |
| `trov:InputsExcluded` | `TROAttribute` | `trov:CanExcludeInputs` | Some input data used by the computations the TRO describes was excluded from the TRO package. |
| `trov:OutputsExcluded` | `TROAttribute` | `trov:CanExcludeOutputs` | Some outputs of the computations the TRO describes were excluded from the TRO package. |

---

(cardinality-constraints)=
## Cardinality Constraints

For each element, the table below gives how many values each of its properties may have.

| Element | Property | Constraint |
|-------|----------|------------|
| Arrangement | `trov:hasArtifactLocation` | At least 1, in an array |
| Arrangement | `rdfs:comment` | At most 1 (string) |
| Arrangement binding | `trov:arrangement` | Exactly 1 |
| Arrangement binding | `trov:boundTo` | At most 1 (string) |
| Artifact | `trov:hash` | At least 1, as an object or an array of objects |
| Artifact | `trov:mimeType` | At most 1 (string) |
| Composition | `trov:hasFingerprint` | Exactly 1 |
| Composition | `trov:hasArtifact` | At least 1, in an array |
| Fingerprint | `trov:hash` | Exactly 1 (object) |
| Hash | `trov:hashAlgorithm` | Exactly 1 (string) |
| Hash | `trov:hashValue` | Exactly 1 (string) |
| Hash | `trov:hashKeyId` | At most 1 (string) |
| Location | `trov:artifact` | Exactly 1 |
| Location | `trov:path` | Exactly 1 (string) |
| Operating procedure | `rdfs:label` | At most 1 (string) |
| Operating procedure | `rdfs:comment` | At most 1 (string) |
| Operating procedure | `rdfs:seeAlso` | At most 1 |
| Performance attribute | `trov:warrantedBy` | Exactly 1 capability |
| TRO | `trov:vocabularyVersion` | Exactly 1 (string) |
| TRO | `trov:wasAssembledBy` | Exactly 1 TRS |
| TRO | `trov:signingMechanism` | Exactly 1 |
| TRO | `trov:wasTimestampedBy` | At most 1 TSA |
| TRO | `trov:createdWith` | At most 1 (object) |
| TRO | `trov:hasComposition` | Exactly 1 |
| TRO | `trov:hasArrangement` | At least 1, in an array |
| TRO | `trov:hasPerformance` | Any number, in an array |
| TRO | `trov:hasAttribute` | Any number, in an array |
| TRO attribute | `trov:warrantedBy` | At least 1, as an object or an array of objects |
| TRP | `trov:wasConductedBy` | Exactly 1 TRS |
| TRP | `trov:procedure` | At most 1 |
| TRP | `trov:command` | At most 1 (string) |
| TRP | `trov:startedAtTime` | At most 1 (string) |
| TRP | `trov:endedAtTime` | At most 1 (string) |
| TRP | `rdfs:comment` | At most 1 (string) |
| TRP | `trov:accessedArrangement` | Any number, as an object or an array of objects |
| TRP | `trov:contributedToArrangement` | Any number, as an object or an array of objects |
| TRP | `trov:hasPerformanceAttribute` | Any number, in an array |
| TRS | `trov:publicKey` | At most 1 (string) |
| TRS | `trov:hasCapability` | Any number, in an array |
| TRS | `trov:hasOperatingProcedure` | Any number, in an array |
| TRS | `trov:customTerm` | Any number, in an array |
| TSA | `trov:publicKey` | At most 1 (string) |

---

(external-vocabularies-used)=
## External Vocabularies Used

TROV uses terms from the following external vocabularies:

| Prefix | Namespace | Usage |
|--------|-----------|-------|
| `rdf:` | `http://www.w3.org/1999/02/22-rdf-syntax-ns#` | `rdf:type` |
| `rdfs:` | `http://www.w3.org/2000/01/rdf-schema#` | `rdfs:comment`, `rdfs:label`, `rdfs:seeAlso`, `rdfs:Class`, `rdfs:subClassOf` |
| `schema:` | `https://schema.org/` | `schema:Organization`, `schema:creator`, `schema:name`, `schema:description`, `schema:dateCreated`. Optional — used in tro-utils for TRO and TRS metadata but not required for conformance. See [TRO Declaration Format — The `@context` Block](tro-declaration-format.md#the-context-block). |

---

(trov-vocab-notes)=
## Notes

**Namespace.** The 0.2 namespace is `https://w3id.org/trace/trov/0.2#`. TROV 0.1 uses `https://w3id.org/trace/trov/0.1#`, and pre-release implementations used `https://w3id.org/trace/2023/05/trov#`; see [Pre-Release Vocabulary Reference](trov-prerelease.md).

**Extensibility.** The capability and attribute type lists are designed to be extended. New TRS capability types and corresponding performance/TRO attribute types can be added as new transparency conditions are identified. Existing TRS certificates and TRO declarations remain valid when new types are introduced.

**Signing mechanism.** TROV is agnostic to the specific signing technology. Current implementations use GPG and X.509/CMS. For GPG, `trov:publicKey` is required in the declaration to bind the key to the signed content. For X.509/CMS, the certificate chain in the `.p7s` file provides identity binding, so `trov:publicKey` is not needed. See [TRO Packages — Signing identity and trust](tro-packages.md#signing-identity-and-trust) for details. The `trov:signingMechanism` property identifies which is used.

**Interoperability.** TROV aims to be interoperable with, rather than to replace, current and future Research Object standards (e.g., RO-Crate), archival formats (e.g., BagIt), and repository layouts. TROV complements the W3C PROV-O ontology for describing general provenance relationships.

**JSON-LD context.** TRO declarations use a `@context` block to map short-form term names to the URIs defined here. See [TRO Declaration Format](tro-declaration-format.md) for the structure and [TRO Declaration Design](tro-declaration-design.md) for the dual-audience rationale.

---

## History

| Date | Change |
|------|--------|
| 2026-12-16 | Added `trov:OperatingProcedure`, `trov:hasOperatingProcedure`, `trov:procedure`, and `trov:command`. |
| 2026-12-15 | Renumbered as TROV 0.2. |
| 2026-12-13 | Added `trov:signingMechanism`, `trov:hashKeyId` and the `hmac-sha256` hash algorithm. Replaced the predefined capabilities and attributes with 13 capabilities, 7 TRP attributes and 7 TRO attributes. Renamed `trov:IncludesAllInputData` to `trov:IdentifiesAllInputData`. Added `trov:TRSCapabilityType` and `trov:TRPAttributeType`, and stated the length of each hash algorithm's values. |
| 2026-04-08 | Added `ArrangementBinding` class, `trov:arrangement` and `trov:boundTo` properties. Updated ranges of `accessedArrangement`/`contributedToArrangement` to `ArrangementBinding`. |
| 2026-03-26 | Added `trov:customTerm` property. Renamed "Named Individuals" to "Predefined Values". |
| 2026-03-22 | Made `trov:publicKey` optional for X.509/CMS signing. Added `trov:createdWith` property. |
| 2026-02-17 | Initial publication. |
