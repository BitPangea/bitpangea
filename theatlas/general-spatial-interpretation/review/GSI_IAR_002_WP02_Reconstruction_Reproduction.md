# WP02 — Controlled reconstruction reproduction

Baseline 9cada0c8c544c7ce0785c846fce9d774f72a6244. Workflow 1883 success. No adopted artifacts modified.

All four manifest digests independently reproduced. Reference record raw 583 bytes SHA-256 8d4c8cf83d7e0f77da663628a54798e4a1ffb3124786673ece7014a10f45e88b; proof record raw 1432 bytes SHA-256 aae1afc5697f83a712681c83badde414815a518220971c7d75bf50a5f876eab2. Both include LF. Geometry and Ground Definition use canonical payload excluding LF as documented in preceding investigation.

Local test copies reconstructed from retrieved content; git blob hashes independently verified: geometry 262e1741a3b9190a7e6424cc3c97e6d963da6ad1, Ground e772c65a648a765178617d77e4fdfadb7ae02bfa, reference 0603abfda3413f4302441712bfd14ba40ea96782. Original Python source blob a6040796afef895a706235423984a9cb47bb620c and JavaScript source blob 53477fe114775d172fd01f7ed950a04179c11a8a independently matched with git hash-object before execution.

| Runtime | Original copies | Payload copies (exactly one final LF removed from geometry and Ground only) |
|---|---|---|
| Python | exit 1, line 33 AssertionError | exit 0, PASS |
| Node.js 22.16.0 | exit 1, line 42 integrity mismatch | exit 0, PASS |

Both payload runs returned vertex_count 128 and matching seven results: origin WORLD; canonical_start_vertex WORLD; first_edge_midpoint WORLD; east_valid_nonworld NON_WORLD; north_valid_nonworld NON_WORLD; valid_survey_outer_nonworld NON_WORLD; invalid_survey INVALID_INPUT. Both reported geometry SHA-256 013248a563f979c56bc34c7951cd542eb990e88c486d0bbbe8b2e9500ea54c54 and Ground SHA-256 40fd371aa7239495f7c939f4c2b6ae9e50cdbaaa2282fe1b237bfa7bf7df2aca. Python additional original area, uniqueness and bounds assertions passed.

This reproduces the reported defect and isolates digest basis as cause for these runs. Payload copies are experimental, not proposed production changes. Original scripts share ray-crossing method; not new independent mathematical qualification. No corrected verifier, adversarial test, full serializer qualification or membership equivalence proof yet. Next inspect governing serialization/adoption contract and propose artifact-specific verification with explicit failure behavior. WP02 OPEN; GSI adoption HOLD.
