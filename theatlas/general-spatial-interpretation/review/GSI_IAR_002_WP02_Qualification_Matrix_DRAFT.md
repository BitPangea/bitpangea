# WP02 — Artifact integrity contract qualification matrix (DRAFT)

Baseline: cb4fbb702f527a5b968962ec0d58f4b5af0cea15; contract blob f9d23e615c64308dc8dd606b2b1eaf3ff16e8a6b. IAR2-05. Reconstruction 1.4 frozen development candidate, not a new adopted verifier.

| ID | Contract obligation | Development evidence / status | Independent task |
|---|---|---|---|
| V01 | Independent trust anchor before manifest use | Six Git blob pins; raw manifest SHA-256; coordinated substitution rejected | Confirm independent pin provenance, recompute bytes |
| V02 | Fixed names, no dynamic resolution | Source-level constant names; bounded local read | Inspect paths, no fetch, no arbitrary manifest filenames |
| V03 | Reject aliases and nonregular files | Missing, symlink, dangling link, directory and FIFO tests; R13-F01 corrected | Rerun and test unprivileged permissions; trusted quiescent ancestor precondition |
| V04 | Bounded read and hash/parse same bytes | lstat, fstat, read size+1, buffer reuse | Inspect descriptor lifecycle; no concurrent hostile replacement claim |
| V05 | Four digest bases | Positive 2/2; canonical payload for geometry and Ground, raw reference and proof | Recompute four SHA-256; verify exactly one terminal LF envelope, no trimming |
| V06 | Integrity/reference/proof linkage | Positive checks and mutation rejection | Inspect explicit field checks versus frozen-byte identity; historical PASS not fresh evidence |
| V07 | Strict decoding and parsing | 31/31 direct parser cases in each runtime; 128-container limit, finite binary64 magnitude, Unicode scalar strings | Rerun; distinguish local restrictions from general canonical serialization; arbitrary numeric representation parity not claimed |
| V08 | Exact mathematical validation | CRPC, distinct vertices, positive area, Survey bounds; 14/14 membership assertions | Verify types and linkage, compare validation order; full generic polygon/schema validation not claimed |
| V09 | Failure taxonomy | 39/39 scenarios expected exit category both; exit 2 rejection, 3 invalid artifact, 4 operational | Inspect untested operational faults and invalid-artifact paths after pins; no general parity claim beyond tested scope |
| V10 | No membership output on failure | 78 negative executions, empty stdout | Independently rerun and inspect output channels |
| V11 | Optimization independence | Python optimized positive and mutation rejection passed | Rerun with -O; inspect security checks |
| V12 | Preserve historical evidence | 12 production and 14 previous verification files unchanged versus 1.3 baseline | Recompute tree/blob identities; preserve all earlier versions |
| V13 | Reproducibility | Local harnesses and raw evidence identities in evidence manifest; GitHub summaries exist | Obtain exact raw files, verify SHA-256, rerun in isolated copies |
| V14 | Scope and environment | Linux only, trusted quiescent directory, privileged local test account; same ray-crossing algorithm | Test standard user; assess preconditions and whether acceptable for intended use |
| V15 | Independent qualification | NOT PERFORMED | Report independently, including failures and evidence gaps |

Disposition: development PASS within tested scope; WP02 remains OPEN for independent qualification. No reconstruction 1.5 unless evidence demonstrates need. No modification of canonical geometry, adoption act, FSF-SPEC-1.0 or SG-SPEC-1.0.
