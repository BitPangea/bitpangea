# GSI — Upstream Dependency Qualification

**Standing:** Candidate proof and dependency assessment; not adopted or independently qualified.

## Source scope

The FSF adoption act §§6–9 adopts the governed core, not every historical candidate capability. The adopted Specification index explicitly identifies sections 01–07 as governing structure and incorporates FMD-01–09 within the production profile. Historical candidate headings in sections 04, 05 and 07 do not override that adoption. Exact clause-level scope remains subject to owner confirmation; no reserved operation is assumed.

Pinned source corpus: commit fad2cadee81dad1b1b408a211eaa57bb52e17227.

- [FSF Specification index](../../foundational-survey-fabric/specification/README.md), blob 81e5c2b33b1148c23a306a90fbfab5b3c8e4d7ae.
- [Specification 04](../../foundational-survey-fabric/specification/04-expressions-geometry/README.md), blob 3eb0e0de1cf13a434815b47b915d1f352f0e371a.
- [Specification 05](../../foundational-survey-fabric/specification/05-operations/README.md): operation output discipline and reserved result algebra.
- [Specification 07](../../foundational-survey-fabric/specification/07-computability-rules/README.md), blob ee08285656f8be7aece55f6df730bbfe8835a726.
- [FMD-06](../../foundational-survey-fabric/formal-design/FSF_Formal_Mathematical_Decision_06_Exact_Geometry_Predicates_and_Polygon_Validation.md), blob d35b2943d4586d59c604f8bbd2810762dec51195, §§5–16,23–25,32–36.
- [Shared doctrine](../../shared-architecture/shared-architectural-doctrine-minimum.md), §§5.2,8–9,11,13.
- [SG adopted Requirements](../../spatial-ground/requirements/Spatial_Ground_Requirements_ADOPTED.md), SG-UP-03.

## Candidate lemma: closed Segment containment

Given a validated nondegenerate Segment [A,B] and validated closed SCPE R, parameterize X(t)=A+t(B-A), 0<=t<=1. Let d=B-A. All coordinates are rational. The Survey Domain is convex, so all generated points on the segment remain in Domain. The lemma concerns geometric containment only, not membership authority.

For each polygon edge [C,D], put e=D-C and w=C-A. Construct an event set T initially {0,1}.

- If cross(d,e) is nonzero, solve t=cross(w,e)/cross(d,e), u=cross(w,d)/cross(d,e). Add t exactly when both parameters lie in [0,1].
- If cross(d,e)=0 and cross(w,d) is nonzero, the lines are distinct parallel lines; add nothing.
- Otherwise the lines are collinear. Choose a nonzero component d_j. Project edge endpoints to t_C=(C_j-A_j)/d_j and t_D=(D_j-A_j)/d_j. Intersect their closed parameter interval with [0,1]. If nonempty, add both clipped endpoints (one if equal).

Sort and deduplicate T exactly. Evaluate X(t) at every event and at the rational midpoint of every consecutive distinct pair using the adopted closed point-in-SCPE semantics. Return candidate containment TRUE iff every classification is INTERIOR or BOUNDARY. Return FALSE only for a valid EXTERIOR witness. Invalid input or failed evaluation is not FALSE.

## Proof argument

Each edge preimage under X is empty, a singleton or a closed interval. The construction enumerates all singleton events and interval endpoints. Between consecutive events, each edge preimage either covers the entire open interval or is disjoint from it. Thus an open interval either lies on the boundary or avoids the boundary entirely. In the latter case continuity and the separation of interior from exterior imply constant classification throughout the connected interval. A rational midpoint therefore witnesses its entire classification. Events and open intervals exhaust [0,1]. Consequently the finite test is necessary and sufficient for closed containment under ordinary planar polygon semantics. The same argument applies to rational points because all event and midpoint witnesses are rational; any real exterior interval contains a rational parameter. No claim about a broader canonical real-coordinate universe is made.

For n edges there are at most 2n+2 distinct events and 4n+3 point classifications. Straightforward edge scanning per classification uses O(n²) rational operations after validation; sorting uses O(n log n) comparisons. These are operation counts, not bit complexity or resource guarantees. Rational division is internal arithmetic, not a new canonical geometry output type.

## Placement

The lemma is a computational consequence of foundational geometry, not an independently authoritative GSI predicate. FSF owns the geometric meaning. GSI may propose using this internal derivation for a documented higher-layer consuming need, subject to authority and exact dependency qualification. Exposing a new canonical FSF operation would require separate FSF governance. The existence of the lemma does not by itself justify GSI scope.

For World extent interpretation, the adopted Ground context must be resolved and equivalence to its point-membership semantics established separately. No geometry-only result may claim independent WORLD/NON_WORLD authority. No new Ground membership value is proposed.

## Adversarial evidence plan

Synthetic fixtures (not canonical World-space): convex contained segment; concave notch with both endpoints contained but exterior interval; boundary-coincident segment; partial collinear overlap; tangent vertex; crossing at vertex; multiple crossings; reversed endpoints; redundant valid collinear vertices; rational intersections; invalid zero-length segment; out-of-Domain input; invalid polygon; operational failure. Verify event deduplication, closed-boundary behavior and exact witnesses. Two independently developed implementations and independent mathematical review remain required. No execution or production polygon counterexample reproduction is claimed here.

## Disposition

R3 AUTH-05/06: candidate derivation documented; owner confirmation, exact clause-set reconciliation, Ground equivalence, consuming-need demonstration and independent proof review remain open. No upstream modification, operation admission, conformance claim or formal adoption.