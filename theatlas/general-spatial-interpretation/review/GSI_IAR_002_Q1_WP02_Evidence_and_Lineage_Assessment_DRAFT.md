# GSI-IAR-002-Q1 — WP02 evidence and lineage assessment

**Standing:** Draft development corrective disposition, not independent acceptance.
**Source checkpoint:** 3b5c37434202d6abfb1617773f6851ce79fcc79c
**Frozen Q1 corpus:** 5471a12621840f7d7b460d93738b94c7ce3cbe7c

## W2-F05 — harness acceptance

The frozen 1.4 harness (d6466fb71614c4fbf2ba3b7a7cd00627310503af) writes detailed JSON before printing a summary. Its final summary does not turn every expected-category or parser deviation into a nonzero process exit. A normal harness exit is necessary but not sufficient. Inspect raw records, not just summary flags.

For qualification require successful harness completion, a complete newly generated JSON evidence file, expected source/artifact identities before and after, runtime/environment provenance, successful syntax checks, both complete positive PASS records validated under the Q1 contract addendum, exact seven named outcomes per implementation, full expected integrity fields and semantic parity, optimized positive acceptance and optimized negative rejection. Verify each expected negative case ID occurs once, both executions have the expected exit and exact matching FAIL category, stdout is empty, and no unexplained stderr or capture fault is accepted. Verify parser case IDs, expected acceptance decisions and both actual outcomes, and account for exploratory cases separately. Compare against frozen scenario definitions, not just evidence self-reported booleans. Missing/duplicate cases, deviations, malformed or incomplete output and identity mismatches must be reported, not silently counted as passes. Preserve original evidence; do not overwrite it during reproduction.

Direct inspection of frozen evidence blobs 77de3549b6f6cf7d3a38e742a75ef6cada9a979e (1.3) and 9354e873f8fa5abc23fc3531d71dd0d3681c9335 (1.4) records Python 3.13.5, Node v22.16.0, Linux kernel 6.18.64. Both record two positive PASS outputs, 14 membership assertions and 39/39 fail-closed scenarios. 1.3 records 38/39 expected categories: directory_file expected 2, Python 4, Node 2; 19/19 specified parser cases and three exploratory cases. 1.4 records 39/39 expected categories (37 exit 2, two exit 4), 31/31 specified parser cases and no exploratory cases. Both record optimized exits 0/2 and unchanged sources/artifacts. This is inspection of historical recorded outputs, not a fresh runtime execution or independent acceptance. No end-to-end exit 3 claim.

Fresh local Python recomputation from retained offline ZIP bitpangea-wp02-offline-evidence-5471a12.zip confirms the four original evidence/harness SHA-256 values and lengths against the existing manifest:

| File | Bytes | SHA-256 |
|---|---:|---|
| test_reconstruction_1_3.py | 10460 | 75661ebb394d68e4cb4c8473975b6b6c91874b9e710373a80f38d2c81911e1eb |
| reconstruction_1_3_evidence.json | 30526 | 0f54b5352bc66ae9a0ca36bda87d4e68ea3cd58ea1b56c75ed885abcbb8a4567 |
| test_reconstruction_1_4.py | 10824 | e96b4d66506c8b9877cc6c4d302b18d52f0ef1942bf67b4cb263e8457eb46155 |
| reconstruction_1_4_evidence.json | 33559 | eba3aa2344eee49b126f9469fb3beef542a65ed1d94779adc21f1e1c4aeaea57 |

All six production raw SHA-256 and Git blob identities were also recomputed from complete stored bytes in that ZIP and match the Q1 contract addendum and retrieved frozen Git identities. The ZIP is developer-retained evidence, not the requested independent reviewer archive.

## W2-F08 — lineage

Direct Git commit inspection establishes the following parent chain:

| Commit | Parent | Root tree | Role |
|---|---|---|---|
| 6787dd65576d4e31faf71cc24ab6233958baa0d9 | 1fdaea642994c7ac08118f29f669506f1a12941a | 9b90645e08e3de895b9cb1f31238f72a0e6e6ca8 | Reconstruction 1.3 candidate submission |
| cb4fbb702f527a5b968962ec0d58f4b5af0cea15 | 6787dd65576d4e31faf71cc24ab6233958baa0d9 | f0e0fa7c25e9b4893441a2747b6cf5e035d5d590 | Reconstruction 1.4 candidates and summaries |
| 58fd3cfd44e4540ace437d9bb457cfd9a180d543 | cb4fbb702f527a5b968962ec0d58f4b5af0cea15 | 4ef76a0f6d7094d2321b9cefc4ede53fa71d5e7d | Qualification matrices and evidence manifest |
| 5471a12621840f7d7b460d93738b94c7ce3cbe7c | 58fd3cfd44e4540ace437d9bb457cfd9a180d543 | 08c561ab52d47d8479a81b5c7e4d836875952235 | Raw evidence and frozen Q1 corpus |

The 1.4 evidence parent_commit field names 6787dd6, the ancestor before the 1.4 submission. It is not a claim that the 1.4 files existed in that ancestor. The matrix baseline names cb4fbb7; the corpus manifest names 58fd3cf and its root tree as source selection baseline; the delivered frozen corpus is 5471a12. The manifest records 512 original source and four raw evidence files, not every file in the full repository. These distinct identities are coherent, not interchangeable. Preserve original metadata, and verify exact source pins and evidence independently rather than relying on ancestor labels alone.

The adopted manifest records creator_period_day as the JSON string "132"; the adopted proof records the JSON integer 132. These representations are preserved by fixed-byte identities. Do not normalize or rewrite either historical artifact, nor infer a generic schema rule or representation equivalence from this instance. Historical proof PASS remains historical, not a fresh reconstruction result.

## Disposition

W2-F05 and W2-F08 documentary corrective dispositions submitted. Together with the separate SG_Artifact_Integrity_Verification_Contract_Q1_Addendum_DRAFT.md, all eight WP02 findings have documented corrective dispositions. Independent acceptance and consolidated V01–V15 qualification assessment remain pending. Reviewer-reported output-device, permissions, parser differential and mathematical corroboration results require original reviewer evidence reconciliation; no new runtime execution is claimed here. Original Q1 review register, adopted artifacts, 1.3/1.4 sources, original contract, harnesses and evidence remain unchanged. Reconstruction 1.4 FROZEN; no 1.5 authorized; formal GSI adoption HOLD.
