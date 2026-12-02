# WP01/WP02 — Frozen independent qualification corpus

**Standing:** Ready for reviewer delivery as a commit-pinned source corpus, subject to recipient archive extraction and identity verification. This is not GSI-IAR-003, independent acceptance, or formal adoption.

## Contents and provenance

The source baseline is 58fd3cfd44e4540ace437d9bb457cfd9a180d543, root tree 4ef76a0f6d7094d2321b9cefc4ede53fa71d5e7d. The four original raw evidence/harness files are included in this directory, not substituted by summaries. All four Git blob identities matched independently computed local identities before submission. Their SHA-256 pins agree with the earlier evidence manifest. The corpus inventory includes 512 original source files and 4 original evidence files. The full repository contains additional supporting records and assets; the compact corpus is focused, not an exhaustive historical audit. The inventory and packaging instructions exclude their own identities to avoid self-reference.

## Reviewer starting points

- ../GSI_IAR_002_WP01_WP02_Independent_Qualification_Assignment_DRAFT.md
- ../GSI_IAR_002_WP01_Qualification_Matrix_DRAFT.md (N01–N12)
- ../GSI_IAR_002_WP02_Qualification_Matrix_DRAFT.md (V01–V15)
- ../GSI_IAR_002_WP02_Raw_Evidence_Manifest.md
- ../GSI_IAR_002_Consolidated_Review.md
- ../GSI_IAR_002_WP01_Normative_Source_Register.md
- ../../../spatial-ground/instance/verification/SG_Artifact_Integrity_Verification_Contract_DRAFT.md

Use the repository commit that introduces this directory, not a moving main branch. Extract the GitHub source ZIP into a fresh directory without newline conversion. From a shell with Python 3, run the following, substituting the extracted repository root for REPO (paths relative to REPO):

```sh
python REPO/theatlas/general-spatial-interpretation/review/wp01-wp02-qualification/verify_corpus.py REPO
python REPO/theatlas/general-spatial-interpretation/review/wp01-wp02-qualification/verify_corpus.py REPO --zip WP01-WP02-review-corpus.zip
```

The second command creates a compact reviewer archive only if all pinned entries pass. The archive can be verified again after extraction using the same script and its extracted root. This utility is not a trust anchor by itself: compare the manifest and utility with the pinned repository; a matching inventory identifies bytes, not semantic correctness. The author has not executed this utility on a full downloaded repository archive in the restricted local environment.

## Offline executable reproduction

Use a trusted, quiescent local Linux directory and an unprivileged account where feasible. Required runtimes: Python 3 and Node.js; development recorded Python 3.13.5 and Node.js v22.16.0. Do not execute an unreviewed script with administrator privileges. Work in copies. From the extracted repository root, with a new output directory outside the source corpus, execute:

```sh
python theatlas/general-spatial-interpretation/review/wp01-wp02-qualification/test_reconstruction_1_3.py theatlas/spatial-ground/instance/verification theatlas/spatial-ground/instance/production /tmp/sg-review-1-3.json
python theatlas/general-spatial-interpretation/review/wp01-wp02-qualification/test_reconstruction_1_4.py theatlas/spatial-ground/instance/verification theatlas/spatial-ground/instance/production /tmp/sg-review-1-4.json
```

Use distinct new output paths instead of overwriting the original evidence files. The harnesses require write access to temporary test directories and may create Python bytecode cache files; run in disposable working copies. Expected 1.3 historical discrepancy: 38/39 negative expected categories, 19/19 specified direct parser cases and three exploratory cases. Expected 1.4: 39/39 negative expected categories, 31/31 direct parser cases; both positives pass and no negative stdout. Inspect actual evidence rather than assuming a zero harness exit proves all tests passed. An attempted supplementary non-root run during packaging timed out without evidence output; unprivileged qualification remains outstanding. Concurrent hostile filesystem changes are outside the stated trusted-directory scope.

## Independent reporting

Review the actual original sources, not only the development reports. Verify the 27 qualification obligations; document evidence, runtime details, counterexamples and limitations. Report WP01 and WP02 separately. If the environment cannot read the full corpus or execute tests, mark those items NOT TESTED or INSUFFICIENT EVIDENCE. Do not infer mathematical independence from two languages implementing the same ray-crossing algorithm. Preserve original independent reviewer responses separately. Original full reviewer reports from GSI-IAR-002 and original 464-chord fixture list are not established as present; this focused package does not resolve that evidence gap.

Formal GSI adoption HOLD. No new canonical operation, constitutional change, or World geometry change. WP03–WP07 remain separate.
