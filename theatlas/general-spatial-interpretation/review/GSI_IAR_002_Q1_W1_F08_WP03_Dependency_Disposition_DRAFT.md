# GSI-IAR-002-Q1 — W1-F08 typed containment dependency disposition

**Standing:** Draft development disposition — TRANSFER TO WP03; qualification required. Not a normative amendment, reviewer closure, or operation admission.
**Source checkpoint:** 0f32b1949e9003a8dec82cabd99bb4384ec1b57c
**Authority:** Founder-approved conditional FSF ownership direction and approval to proceed with this disposition.

## 1. Evidence and governing precedence

All source identities below are Git blobs retrieved at the source checkpoint. Historical design language is interpreted under the adopted Act, not retroactively rewritten.

| Source | Git blob | Relevant scope |
|---|---|---|
| FSF Canonical Specification Adoption Act | b53e9f0accb3f41a864cfad0e716ea8482f34237 | §§3,6–9: editorial continuity, governed core, reserved capabilities, authority |
| FMD-06 Exact Geometry Predicates and Polygon Validation | d35b2943d4586d59c604f8bbd2810762dec51195 | §§1–2,5–7,12–16,23–34,40–43: typed behaviors, exact results, validation, membership boundary |
| Specification 04 README | 9798bd7c4e8f5d431c73519e32b2c4542b9af0b6 | Generic containment entries at lines 202,417,602; governing-standing notice limits scope |
| Specification 05 README | 4760dba1213ccaf348cd67b7eb94868f25aaed11 | Generic containment entries at lines 43,133,215; Operation Output Discipline |
| Conformance 02 README | 65258c434f2875ede81479c3bce22b487b867ee5 | Generic containment entries at lines 117,304; proof scope does not expand authority |
| Shared Architectural Doctrine minimum | 58999ae3d967d0ed80b0d580864a57912360a23e | §§5,13: lowest correct layer, dependency not ownership, governed scope change |
| Adopted Spatial Ground Requirements | 76780dbfcb6815cc3b3b10812c1ab797b04adb52 | SG-DOWN-01, SG-UP-03: reference without redefinition; sole membership authority |
| GSI Requirements R3 draft | 7fda6e4b6b0b76946193eb5ebccce8f2f142e1fc | CORE-01, AUTH-02, AUTH-06, EVAL-01, EVAL-03: consuming need, qualification, scope and outcomes |

## 2. Typed reading

FMD-06 §1 enumerates twelve minimum executable behaviors. §§13 and 23 define closed Point membership/containment in an SCPE; §25 defines SCPE containment and permits an exact proof using vertex inclusion and proof that no boundary Segment leaves the containing SCPE. The latter is an algorithmic obligation within SCPE containment, not an independently enumerated standalone Segment–SCPE operation.

| Input types / behavior | Disposition |
|---|---|
| Point equality/order; orientation; Point-on-Segment; Segment intersection | Named core, exact typed semantics |
| Point-on-boundary; Point-in-SCPE; Point containment | Named core, closed extent |
| Polygon simplicity/connectedness | Named core |
| SCPE–SCPE containment/equality | Named core |
| Strict Point interior / proper SCPE containment | Defined in §§24,26; specific proof mapping pending |
| SCPE disjointness/touch/interior overlap | Defined in §§29–31; minimum executable mapping unresolved |
| Standalone SCPE-containing-Segment | Not separately admitted; conditional FSF ownership; qualification required |
| Standalone Segment–SCPE disjointness | Not separately defined/admitted here; excluded |
| General Boolean/composite outputs | Reserved under Act §7 |

Generic containment lists do not admit arbitrary type combinations. Named core does not certify an implementation. FMD-06 remains preserved as historical design; adopted H=1,000,000 Pang supersedes its earlier numerical-capacity uncertainty. Classification outputs in §§5,7,32 are distinct from Boolean predicate outcomes; invalid Survey references are not exterior. Operational failure or unsupported dependency is not FALSE or NON_WORLD.

## 3. WP03 qualification obligations

Before any standalone operation can be proposed for admission:

1. Identify an actual consuming responsibility and concrete use case; establish why direct use of existing upstream capabilities is insufficient. A mathematical proof or a convenient API alone is not demonstrated need.
2. Establish lowest correct ownership and distinguish an internal algorithmic helper for existing SCPE containment from a separately governed interface. FSF is the conditional owner of general geometric semantics; GSI must not establish competing canonical semantics.
3. Define exact input types, preconditions, boundary semantics, outputs, validation and failure behavior, normalization/interchange obligations, and conformance scope through the responsible owner.
4. Reconcile the existing exact event-partition derivation and independent evidence, including source identities and the unresolved original 464-chord fixture provenance. Do not equate finite tested agreement with general equivalence.
5. Establish qualification evidence and adversarial coverage for any proposed signature. If a membership-derived GSI operation consumes the result, demonstrate equivalence to Spatial Ground membership under WP05 for the applicable context.
6. Record the governing disposition and any required Specification succession/adoption action before admitting a new normative operation. No implementation-only scope expansion. If need is not demonstrated, retain exclusion.

## 4. Disposition and preservation

W1-F08: **TRANSFER TO WP03 — QUALIFICATION REQUIRED**. WP01 may account for the observation as routed, but independent acceptance and downstream resolution are pending. N07/N09 remain subject to Q2 review; no assertion that all dependency obligations pass.

The original consolidated Q1 register remains a baseline record. This addendum records the subsequent disposition without overwriting the original finding. The existing mathematical dependency inventory, upstream qualification addendum, proof and adopted sources remain unchanged. No FSF, SG or GSI requirement, operation, result taxonomy, production artifact or executable is modified by this record.

WP03 remains open. WP05 remains separate. Formal GSI adoption HOLD. Reconstruction 1.4 FROZEN. No new operation admitted.
