# GSI — FSF Mathematical Dependency Inventory

**Standing:** Draft qualification inventory; not an adoption or conformance claim.
**Source baseline:** 35e7826cf6c48fbdd9fe6b66ee684acc04e9d3b7

## Authority

FSF-SPEC-1.0 Adoption Act §§3,6,7,9 governs adopted core and reserved scope (blob b53e9f0accb3f41a864cfad0e716ea8482f34237). FMD-06 (blob d35b2943d4586d59c604f8bbd2810762dec51195) defines exact predicates. Conformance/02-mandatory-core/README.md (blob 94191340ba0fef65880e785021d54b5dbe74d62b) enumerates proof families, not unrestricted type combinations. SG Requirements SG-DOWN-01 and SG-UP-03 prohibit parallel Survey semantics and independent World membership.

## Typed inventory

| Inputs | Operation | FMD-06 | Standing |
|---|---|---|---|
| Point, Point | equality/order | 3–4 | core |
| Point, Point, Point | orientation | 5 | core |
| Point, Segment | incidence | 6 | core |
| Segment, Segment | intersection class | 7–11 | core |
| Point, SCPE | boundary/membership | 12–16,23,32 | core |
| cycle | simplicity/validity | 17–20 | core |
| SCPE | connectedness | 21–22 | core |
| SCPE, Point | strict interior | 24 | defined; specific proof mapping pending |
| SCPE, SCPE | containment | 25 | core |
| SCPE, SCPE | proper containment | 26 | defined; specific proof mapping pending |
| SCPE, SCPE | equality | 28 | core |
| SCPE, SCPE | disjoint/touch/interior overlap | 29–31 | defined; explicit executable scope pending |
| SCPE, Segment | containment | 25 indirect | unqualified standalone combination |
| SCPE, Segment | disjointness | not separately defined | unqualified |
| other type combinations | any | not established here | excluded pending owner qualification |

Core denotes identifiable adopted capability, not independent implementation qualification. FMD-06 §2 INVALID is input validation, not geometric false; §§5,7,32 specify classification outputs, not Boolean predicates. §33 invalid Survey points must not become EXTERIOR. Adopted H=1,000,000 Pang governs. Execution failure is not evidence of invalid input or false geometry. Exact algorithm freedom (§§15,36) does not authorize new predicate semantics. §43 independent agreement is required.

## Architectural routing

FSF owns general mathematical semantics. SG alone owns WORLD/NON_WORLD (FMD-06 §§34,40–41; SG-UP-03). GSI may classify expression participation only under documented consuming need, qualified dependencies and demonstrated equivalence where Ground membership is consumed. Segment containment proof is development evidence, not a new canonical interface. No extension until consuming need and owner route are established. Reserved capabilities remain excluded per Adoption Act §7.

## Additional documentary findings

Active Conformance Section 02 README retains candidate adoption, open H, superseded ±1,000,000 and open Specification identity statements. FMD-06 header and §33 retain historical candidate standing and unresolved H; §§40,48,50 require standing review. Preserve historical design record; clarify current governing standing through explicit references rather than retroactive mathematical amendment. Compare Step 11 adopted Conformance HTML and serialization README with active versions before editorial propagation. Audit broader Conformance and Reference Vector standing. No finding closed by this inventory.

## Limits

No complete Reference Vector mapping, full FMD01–09 audit, exhaustive semantic audit, runtime test, or independent conformance claim. No changes to FSF, Ground, adopted artifacts or GSI Requirements. WP01 remains open.
