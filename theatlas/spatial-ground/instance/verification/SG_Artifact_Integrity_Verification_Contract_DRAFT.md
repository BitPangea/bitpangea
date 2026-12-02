# Spatial Ground — Artifact Integrity Verification Contract

Standing: DRAFT, instance-specific verification remediation; no adoption or change to SG-SPEC-1.0 or FSF-SPEC-1.0. Baseline ca5e32d00b5e378e61b5d8d8e9a9727f771e6d3b.

## Basis

FSF Specification 06 (112bbc287e5946a856cf28a8c0bfa8e1089c58b6) requires validated normalized geometry, compact UTF-8, no BOM or insignificant whitespace, deterministic keys, no duplicates, no unknown fields, NFC and exact numeric strings. Integrity is above mathematics. SG adoption closure (085947bf0b010ff58a2961be270f394d6aff5399) records adopted instance and historical reconstruction PASS; retain unchanged, distinguish current reproduction failure. Manifest (590fc537a32b7d336e7ad59b7257815e6e42acfa) and integrity record (757be16b58704813e554662a9cf403e5e433068b) establish instance-specific expected digests. The latter explicitly identifies canonical UTF-8 geometry bytes and length 10010. Ground payload basis and raw record bases are reproduced evidence, not explicit general manifest rules.

## Proposed frozen-instance verification

Trust anchor: independently pinned manifest bytes (Git blob above), not an untrusted manifest supplied alongside mutable files. Verify manifest identity before using its fixed filenames and digests; reject substitution, path traversal and symlink escape. Read each file once into bounded byte buffers; hash and parse those same buffers. No dynamic reference fetching.

| Artifact | Stored bytes | Digest basis | Expected SHA-256 |
|---|---:|---|---|
| SG_World_Production_SCPE_01.fsf-cjson.json | 10011 | first 10010 bytes, exactly one terminal LF envelope | 013248a563f979c56bc34c7951cd542eb990e88c486d0bbbe8b2e9500ea54c54 |
| SG_World_Ground_Definition_01.sg-cjson.json | 276 | first 275 bytes, exactly one terminal LF envelope | 40fd371aa7239495f7c939f4c2b6ae9e50cdbaaa2282fe1b237bfa7bf7df2aca |
| FSF_World_SCPE_Production_Reference_0001.json | 583 | complete stored bytes | 8d4c8cf83d7e0f77da663628a54798e4a1ffb3124786673ece7014a10f45e88b |
| SG_World_Production_Conformance_Reconstruction_Proof_01.json | 1432 | complete stored bytes | aae1afc5697f83a712681c83badde414815a518220971c7d75bf50a5f876eab2 |

Require exact stored lengths and one LF for the two payload envelopes; reject missing LF, CRLF, multiple LF, BOM, extra whitespace and altered payloads. This is a strict frozen-instance storage policy, not a universal FSF-CJSON or SG-CJSON rule. Diagnostic payload-only copies remain separate. No trim, parse/reserialize, coordinate normalization or repair before hashing. Report raw and payload digests with explicit labels. Verify integrity record identity and cross-check its target, length, algorithm and digest against manifest; verify reference identity, artifact, specification and digest, Ground leaf linkage, proof record identity and declared result. A historical PASS field is not a fresh test.

After integrity succeeds, strict UTF-8 and duplicate-aware parsing, type and linkage checks, exact CRPC and existing reconstruction assertions apply. Frozen-byte authentication is not general serializer/schema or polygon-validation qualification. Do not claim broader conformance. No membership results on failed verification. Distinguish integrity mismatch, invalid artifact, operational failure and valid membership results; nonzero exit for failures. No assert-only security checks that disappear under optimization.

## Implementation and acceptance plan

Separate versioned Python and Node verification candidates; retain original scripts and adopted files unchanged. Positive: original stored artifacts pass all four digests and seven membership assertions in both runtimes. Negative: coordinate mutation, Ground leaf mutation, missing/extra LF, CRLF, BOM, duplicate key, reordered keys, altered reference/proof/manifest/integrity record, missing file, invalid UTF-8, oversized file, symlink escape, and simultaneous artifact/manifest substitution. Fail closed before membership output; verify original scripts and production blobs unchanged. Record exact versions, inputs, exit status and output. Independent review required before qualification. No new mathematical predicate or adoption authority. WP02 OPEN.
