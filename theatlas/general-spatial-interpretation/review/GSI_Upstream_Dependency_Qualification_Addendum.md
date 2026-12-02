# GSI — Upstream Dependency Qualification Addendum

Standing: draft qualification record; no new normative authority. Baseline 79bbe7c9e0f8ecd27e72cb4ff7de1cd323dd7a18.

Preserves the original GSI_Upstream_Dependency_Qualification_DRAFT.md (blob cb69f48d7db59fb3e575746b2ba5b80d1101d79c). This addendum supersedes its provisional placement recommendation only to the extent of the Founder-approved conditional FSF ownership direction: FSF owns a potential standalone Segment–SCPE predicate; admission and execution deferred until demonstrated consuming need and separate governance. No GSI-local canonical substitute.

## S02 — Typed dependency boundary

FMD06 blob d35b2943d4586d59c604f8bbd2810762dec51195 §1 explicitly lists twelve minimum executable behaviors. Adoption Act blob b53e9f0accb3f41a864cfad0e716ea8482f34237 §§6–9 adopts exact core predicates, not arbitrary combinations. FMD06 remains historical; its pre-adoption standing is superseded only within the adopted core.

| Behavior | Dependency disposition |
|---|---|
| Point equality/order, orientation, Point-on-Segment, Segment intersection | Named minimum core; applicable typed semantics govern |
| Point-on-boundary, Point-in-SCPE, Point containment | Named minimum core; closed SCPE semantics |
| Polygon simplicity/connectedness | Named minimum core |
| SCPE containment/equality | Named minimum core; FMD06 §25 containment |
| SCPE disjointness/touch/interior overlap | Defined §§29–31; minimum executable qualification mapping unresolved |
| Segment–SCPE containment/disjointness | Not separately named in minimum set; no admitted standalone dependency |
| General Boolean/composite output | Reserved under Act §7 |

Named core does not certify an implementation. No generic containment entry admits all cross-type combinations.

## S03 — Result discipline

FMD06 §2 TRUE/FALSE/INVALID is a predicate truth/validation contract; classification operations have their own result types. §33 invalid Survey input is not exterior. GSI must distinguish valid result, invalid input, unqualified dependency and operational failure. These are draft conceptual categories, not an adopted API or FSF error taxonomy. No failure becomes FALSE or NON_WORLD.

## S04 — Derivation and admission

Specification 05 Operation Output Discipline distinguishes mathematical answers from canonical operation closure. Preserve original exact event-partition lemma as development evidence; no standalone operation admitted by proof. Independent reviewer evidence supports mathematics but does not qualify production conformance. No execution authorization or new test claim.

## S05 — Ownership and membership

SG-DOWN-01 and SG-UP-03 (blob 76780dbfcb6815cc3b3b10812c1ab797b04adb52) preserve Survey ownership and sole Ground membership authority. Shared doctrine §§5,13 (blob 58999ae3d967d0ed80b0d580864a57912360a23e) governs placement and scope change. Demonstrated consuming need, immutable artifact resolution and Ground equivalence remain required. No geometry-only independent membership authority.

## Disposition

S01 Mandatory Core paired editorial correction verified at baseline. S02–S05 consolidated, not closed. WP01 remains open; complete semantic audit, historical integrity comparison, deployment and independent review pending. Formal GSI adoption HOLD.
