# General Spatial Interpretation — Requirements

**BitPangea · The Atlas**
**Revision:** R3
**Status:** DRAFT — not adopted

## Normative convention

Within this draft, shall and shall not express proposed mandatory obligations; may expresses permission. No obligation acquires adopted standing through this draft. A governing context identifies the applicable rule versions and Ground instance or explicitly noncanonical alternative. Semantic outcomes are governed results or rejections; operational failures indicate inability to establish an outcome.

## Governing head

**GSI-CORE-01 — Interpretation without redefinition.** GSI shall provide shared, reproducible spatial interpretation above established Survey reference and World membership without creating competing authority. Each admitted responsibility shall satisfy the shared architectural placement and scope-change rules and serve a documented consuming need not adequately met by direct upstream use.

## Core requirements

- **GSI-CORE-02 — Dependency fidelity.** GSI shall consume the adopted normative scope of FSF-SPEC-1.0, SG-SPEC-1.0 and the adopted World-space instance by immutable reference without redefining their semantics. Where the exact adopted clause set or standing is ambiguous, GSI shall obtain recorded clarification from the owning authority before qualifying the affected dependency; historical candidate wording shall not independently establish authority.
- **GSI-CORE-03 — Exactness.** Governed exact interpretations shall preserve exact input meaning without silent approximation or snapping.
- **GSI-CORE-04 — Determinism.** GSI shall assign one governed semantic outcome to identical input meanings, operation and governing context, including governed rejection outcomes. Operational failures shall be distinguished from semantic outcomes and shall not change their meaning.
- **GSI-CORE-05 — Representation independence.** Equivalent valid representations shall not change geometric interpretation.
- **GSI-CORE-06 — Finite evaluation.** Every admitted operation on valid supported inputs shall have a demonstrated finite exact evaluation procedure. Resource limits shall not redefine semantic results; inability to complete evaluation shall be reported as failure.

- **GSI-CORE-07 — Hidden-state independence.** GSI shall not allow cache contents, evaluation history, order, concurrency, requester identity or platform to alter governed semantic outcomes for identical inputs, operation and context.

## Authority and constitutional requirements

- **GSI-AUTH-01 — Constitutional subordination.** GSI shall preserve one World, exactly 21,000,000 Parcels, finitude, no expansion, no duplication and a single digital supercontinent; GSI shall not establish or revise constitutional truths.
- **GSI-AUTH-02 — Membership preservation.** GSI shall treat Spatial Ground as the sole architectural source of canonical World membership. Point membership remains exactly WORLD or NON_WORLD. Extent classifications shall be derived from membership over the locations denoted by valid geometry; they shall not introduce Ground membership values. Geometry-based computation shall be used for canonical membership-derived results only where equivalence to the governing membership semantics is demonstrated for the applicable context.
- **GSI-AUTH-03 — Entity separation.** Geometric equivalence shall not establish entity identity; entity geometry associations and cadastral assignments remain with their responsible authorities.
- **GSI-AUTH-04 — Relationship separation.** Geometric predicates shall not independently establish or redefine any adopted constitutional concept, including Parcel Boundary, Coordinate, Adjacency, Contiguity, Distance and Direction. Generic geometric contact or connectedness shall not alone establish constitutional Adjacency or Contiguity.
- **GSI-AUTH-05 — Capability restraint.** GSI shall not assume unsupported upstream capabilities or create parallel lower-layer authority. Exact finite derivation of consequences from adopted semantics is permissible only within GSI's proper responsibility and with demonstrated equivalence to those semantics; new or altered upstream truth shall be routed to its owner under shared doctrine.

- **GSI-AUTH-06 — Dependency qualification.** GSI shall document and demonstrate an exact dependency path for each admitted operation and input combination, identifying adopted primitives, rules and any proved derivation. Ambiguous ownership or missing upstream semantics shall be referred to the responsible authority and affected combinations excluded until resolved. Segment-in-SCPE containment remains unqualified pending a recorded placement decision and proof.

- **GSI-AUTH-07 — Non-World Survey geometry.** Valid Survey expressions outside canonical World-space may be evaluated as Survey geometry but shall not thereby acquire constitutional World structure, Parcel standing or independent World identity.
- **GSI-AUTH-08 — Recognized World Properties.** GSI shall preserve The Extent, The Region and The Cluster as adopted constitutional concepts. Technical scope exclusions shall not deny their recognition; implementation choices shall not impose new constitutional thresholds, geometries or Parcel counts. Region shall not be required to be contiguous merely by technical choice, and geometric connectedness alone shall not establish Cluster identity.

## Interpretation and evaluation requirements

- **GSI-EVAL-01 — Explicit scope.** GSI shall govern admitted geometry types, operations, input combinations and result semantics, documenting the consuming need and proper responsibility for each admission. Unadmitted combinations shall not silently acquire semantics.
- **GSI-EVAL-02 — Validity.** GSI shall validate inputs and applicable governing context before issuing successful interpretations.
- **GSI-EVAL-03 — Outcome distinction.** GSI shall distinguish successful negative results from invalid input, invalid governing definitions, unresolved references, unsupported operations, incompatible context, dependency failures and implementation failures. No unsuccessful outcome shall be interpreted as false, NON_WORLD or another successful negative result. The Specification shall govern outcome precedence and upstream mappings.
- **GSI-EVAL-04 — Boundary fidelity.** GSI shall preserve inherited boundary semantics, including inclusion of the canonical World limit.
- **GSI-EVAL-05 — Context identification.** GSI shall identify applicable governing versions, adopted instance, operation and exact input meanings sufficiently for independent reproduction. Evidence shall contain or identify resolvable immutable records; a digest alone or mutable path alone shall not suffice.

- **GSI-EVAL-06 — Context isolation.** GSI shall bind each result to one explicit governing context and distinguish canonical, historical, synthetic and candidate contexts. Noncanonical results shall not claim canonical World standing; comparisons across contexts shall be unsupported unless explicitly governed.

## Preservation and verification requirements

- **GSI-PRES-01 — Derived result discipline.** Computed results, caches and indexes shall not override authoritative inputs or rules.
- **GSI-PRES-02 — Justified persistence.** GSI shall not mandate permanent result storage without a demonstrated requirement assigned to an identified responsible authority. Preserved evidence shall identify its governing context.
- **GSI-PRES-03 — Semantic succession.** GSI shall identify governing versions and preserve recoverability of historical meaning for evidence required by the responsible authority. Upstream succession shall be evaluated under the applicable compatibility rules; incompatible or unqualified transitions shall not silently reinterpret prior inputs or results.
- **GSI-CONF-01 — Independent agreement.** Conformance shall test exactness, validity, equivalence, boundary behavior, outcome distinctions, hidden-state independence and agreement between at least two independently developed implementations before qualification.
- **GSI-CONF-02 — Specification precedence.** Conformance and Reference Vectors shall test governed semantics, not create missing rules.

## Review disposition

R3 retains all R2 identifiers and adds CORE-07. Independent re-review, adopted FSF clause-set clarification and the Segment-in-SCPE responsibility decision remain required before adoption. No proof or conformance is claimed. See [R3 review reconciliation](../review/GSI_Requirements_R3_Review_Reconciliation.md).

## Qualification gates

Point, Segment and SCPE and the candidate relationships remain provisional. Specification qualification shall establish ordered type-pair coverage, exact dependency paths, point-set universe, membership equivalence, finite procedures, validation precedence and resource policy. Limit-only contact, cross-type equivalence and directional or over-inclusive boundary contact remain open; no class count or predicate is adopted here. General Boolean output algebra and general exact distance scalars remain outside assumed scope.

## Development structure

Requirements → Specification → Conformance → Reference Vectors. Review and adoption are separate from drafting and technical verification.

## Review basis

- [Responsibility model](../review/GSI_Architectural_Responsibility_Model.md)
- [Minimum ontology](../review/GSI_Minimum_Spatial_Ontology.md)
- [Relationship vocabulary](../review/GSI_Spatial_Relationship_Vocabulary.md)
- [Authority, computation and persistence](../review/GSI_Authority_Computation_Persistence.md)
- [Evaluation contract](../review/GSI_Evaluation_Contract.md)
- [Mathematical dependency assessment](../review/GSI_Mathematical_Dependency_Assessment.md)

Additional review basis: [Constitutional compatibility](../review/GSI_Constitutional_Compatibility_Review.md), [Constitutional clause assessment](../review/GSI_Constitutional_Clause_Assessment.md), and [R1 traceability](../review/GSI_Requirements_R1_Traceability.md). See also [R2 traceability](../review/GSI_Requirements_R2_Traceability.md), [constitutional source consolidation](../review/GSI_Constitutional_Source_Consolidation.md), and [R3 review reconciliation](../review/GSI_Requirements_R3_Review_Reconciliation.md).

Reference first. Interpret above.
