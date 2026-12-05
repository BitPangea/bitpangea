# GSI-IAR-002-Q2 — Consolidated corrective regression

**Standing:** Development targeted regression PASS; independent Q3 qualification pending.
**Reviewed source:** 04b71f602124d0159822d730537855d05c46a76d
**Frozen Q2 source:** 4043b521d72529da918f9a6ab484c821f9e9c1a7

## Repository regression

Complete recursive trees (not truncated): 688 Q2 originals, 693 corrected files, 681 unchanged, seven modified, five added, zero deleted. Modified originals exclusively FSF: Conformance 07 README; Conformance 08 and 10 README/index pairs; Specification 01 README/index pair. Protected original identities unchanged: FSF formal-design 11, historical review 43, SG production 12, verification 20, frozen corpus seven (93 total). Pages #1913–1917 completed successfully; deployment status does not establish live-byte equivalence.

## Targeted source checks

| Finding | Corrective commit | Development check |
|---|---|---|
| Q2-N01 / W1-F05 | ddba449 | Exact single deletion relative to Q2; other eight open entries retained; paired HTML already excludes H |
| Q2-N02 | 0703e55 | Both representations contain Act §5 identifiers, conditional serialization and open final schema; Mandatory Core proof language aligned |
| Q2-N03 | 0703e55 | Both distinguish independently implementable adopted profile and applicable proof obligations; each original open-work block preserved verbatim |
| Q2-N04 | 50043d3 | Source-confirmed mismatch maps to exit 4; supplementary text identifies scope and non-execution |
| Q2-N05 | 50043d3 | Strict parsed comparison, exact fields/types, original byte preservation and canonical artifact distinction documented |
| W1-F07 | 04b71f6 | Both notices replaced; residual conditional H and prototype heading removed in HTML; both open-work blocks unchanged |

Nine targeted automated source checks passed (N01; N02/N03/W1-F07 each paired; N04/N05). These are narrow content assertions, not exhaustive semantic, accessibility, live-byte or executable tests. No fresh reconstruction execution. WP02 remains Founder-accepted PASS WITH OBSERVATIONS for frozen 1.4; no 1.5. WP01 REVISE pending independent Q3, especially N03,N04,N05,N12 and partially verified W1-F05/F07. W1-F08 remains transferred to WP03. All other holds remain.

## Evidence preservation

Original GB3 files remain locally available. Fresh byte-length/SHA-256 check 4/4 against supplied manifest; ZIP 89 entries, CRC test passed. Local Git blob identities: report e35fe17e77efa8d75ac18b7e1449547d005a83c4; findings CSV 859acb33caee4be794b32db76792c945398c72b1; matrix CSV 7a5ae9e3d7c974af8a91fb33caa016e1f48f6c19; ZIP 0f5d268bfb6af30d0cdcd8565854929be97ae5b6. Exact-byte repository transfer remains blocked by lack of direct local-file-to-GitHub upload bridge; the manifest/decision record is not original evidence. No substituted archive. Earlier reviewer evidence gaps and 464-chord fixture gap remain open.
