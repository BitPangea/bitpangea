# GSI-IAR-002-Q1 — WP02 consolidated qualification assessment

**Standing:** Development documentary remediation complete; independent qualification pending. No adoption or generalized verifier certification.
**Assessed checkpoint:** 7b3f2853ef9a40ff520af06002ee511f00ef6762
**Frozen Q1 baseline:** 5471a12621840f7d7b460d93738b94c7ce3cbe7c

## Evidence basis

Original qualification matrix 3f10e8dbe4cda4abd18c12264219d404725e9110; original contract f9d23e615c64308dc8dd606b2b1eaf3ff16e8a6b; Q1 contract addendum 00af635465bf19667b4bfe08b42d4dcf9c64c0b9 (3b5c374); evidence and lineage assessment 27beacfe92a04a91b79e3430622ef5e0f7ff9b0e (7b3f285). Python 1.4 53a12624a8caa529af4e638ca85e8d43b79940da; Node 1.4 8fa469ce3cc864bcf47abb93a0d429dd21921d38; frozen harness d6466fb71614c4fbf2ba3b7a7cd00627310503af; evidence 9354e873f8fa5abc23fc3531d71dd0d3681c9335.

Fresh developer-side Python hash computation on retained offline ZIP bitpangea-wp02-offline-evidence-5471a12.zip confirms all six complete production raw SHA-256 and Git blob values in the addendum, four original harness/evidence SHA-256 and Git blob values, and both 1.4 source identities. This is an identity cross-check against previously retrieved frozen Git objects; it is not independent reviewer provenance. Historical JSON results inspected; no new runtime reproduction claimed.

## V01–V15 assessment

| ID | Development disposition | Independent qualification requirement |
|---|---|---|
| V01 | Scoped source inspection and six raw hashes reconciled (F04); six Git SHA-1 pins, raw manifest SHA-256, four manifest digest checks enforced; not all six raw SHA-256 separately enforced | Recompute from trusted adopted commit; review common-mode pins and integrity record limitation |
| V02 | Fixed filenames and local bounded read inspected; no dynamic manifest resolution | Inspect exact paths and absence of dynamic fetch |
| V03 | Recorded negative scenarios pass; trusted quiescent Linux scope; hard links/extra files/search-only directory not categorically rejected (F07) | Reproduce unprivileged cases and verify scope; no hostile concurrent filesystem claim |
| V04 | Source inspection supports bounded descriptor read and same-buffer hash/parse; no hostile race guarantee | Inspect lifecycle and failure paths |
| V05 | Four digest bases documented; six raw artifact hashes recomputed; original positives record matching digests | Independently verify payload envelope and exact bases |
| V06 | Explicit linkage checks distinguished from byte-only fields (F06) | Inspect actual predicates and pinned fields; no generic schema claim |
| V07 | Historical 31/31 specified parser decisions per runtime; local depth/numeric/Unicode policy; direct parser route not accepted verifier input | Reproduce; inspect differential corpus and limitations |
| V08 | Historical 14/14 membership assertions; validation order distinction documented (F03); no generic polygon or general equivalence claim | Review exact arithmetic and order; reproduce independent mathematical corroboration if evidence available |
| V09 | Historical 39/39 expected categories, 37 exit 2 and two exit 4; exit 3 inspection-only; output fault limitations and caller acceptance documented (F01,F02) | Explicitly assess untested exit 3 and output faults; no pin bypass; no full taxonomy parity claim |
| V10 | Historical 78/78 negative executions empty stdout; complete PASS object plus exit 0 required (F02) | Verify both streams and capture failures; distinguish reported device-fault cases |
| V11 | Historical optimized positive exit 0 and mutation exit 2; source inspection shows explicit checks | Reproduce and inspect optimized results |
| V12 | All 12 original production and 19 original verification identities preserved versus frozen Q1; lineage and metadata types documented (F08) | Verify earlier baseline and exact preservation independently |
| V13 | Four raw evidence identities verified; harness acceptance requires actual complete JSON inspection, not exit alone (F05,F08) | Reproduce from pinned corpus, compare individual cases, retain new raw outputs |
| V14 | Trusted quiescent local Linux scope documented; historical developer environment Python 3.13.5/Node 22.16.0; reviewer unprivileged results reported, not independently reconciled (F07) | Confirm execution environment and permissions; review suitability for intended scope |
| V15 | PENDING — no independent Q2 acceptance | Independent scoped verdict, evidence identities, failures and limitations |

V01–V14 have development evidence/dispositions, not unconditional independent PASS. V08/V09 limitations remain explicit. V15 pending.

## Finding traceability

F01,F02,F03,F04,F06,F07: contract Q1 addendum, 3b5c374. F05,F08: evidence and lineage assessment, 7b3f285. All eight corrective dispositions submitted. Original register remains frozen; no independent finding closure claimed.

## Combined preservation regression

Complete recursive Git trees compared at frozen Q1 and assessed checkpoint (neither truncated): 679 original files, 687 current, 615 original identities unchanged, 64 modified, eight added, zero deleted. Original FSF formal-design 11/11 and historical review 43/43; Spatial Ground production 12/12 and verification 19/19; frozen qualification directory 7/7 unchanged (92 protected original files). New contract addendum is an addition, not an original verification file modification. Pages #1903–1910 success; latest source checkpoint readback confirmed. Live-byte equivalence not established by deployment status.

## Holds and Q2 entry

WP01 nine dispositions, WP02 eight dispositions; W1-F08 routed to WP03, not admitted. WP01 58/58 targeted rescreen, 139-file identity inventory, 14 open-work comparisons; comprehensive content-level review remains outstanding. Original independent reviewer archive and Grok raw outputs remain unreconciled; reported Q1 results must not be converted into new executions or acceptance. Prepare commit-pinned Q2 package with exact changed and protected identities, documentary limitations, independent acceptance criteria and raw-output requirements. No Reconstruction 1.5 indicated by this documentary assessment; 1.4 frozen. WP03–WP07 separate. Formal GSI adoption HOLD.
