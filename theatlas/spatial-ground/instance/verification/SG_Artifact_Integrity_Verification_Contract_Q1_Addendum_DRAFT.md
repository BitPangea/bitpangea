# Spatial Ground — Frozen Reconstruction 1.4 verification contract Q1 addendum

**Standing:** Draft instance-specific qualification addendum; no adoption or change to FSF-SPEC-1.0 or SG-SPEC-1.0.
**Source checkpoint:** c645a2c03140b6ae1e061bee313c34e849a089d5
**Frozen Q1 corpus:** 5471a12621840f7d7b460d93738b94c7ce3cbe7c
**Original contract:** Git blob f9d23e615c64308dc8dd606b2b1eaf3ff16e8a6b (preserved).
**Applicable candidates:** Python 53a12624a8caa529af4e638ca85e8d43b79940da; Node 8fa469ce3cc864bcf47abb93a0d429dd21921d38.

## W2-F01 / W2-F02 — acceptance and failure boundaries

Source inspection confirms that both candidates authenticate all six fixed files by exact length and Git blob SHA-1, and the manifest by raw SHA-256, before strict parsing. Ordinary malformed-file mutations therefore fail the identity gate, not the later invalid-artifact path. The recorded 39 negative scenarios comprise 37 expected exit 2 and two expected exit 4 cases, with all 78 negative executions producing empty stdout. No end-to-end exit 3 case is established. Direct parser tests (31/31 expected acceptance decisions in each runtime) exercise parsing in isolation; they are not an accepted verification input route. Exit 3 classification is source-inspected, not independently exercised end-to-end; no pin bypass, repinning or weakening is authorized.

For a successful verification, the caller must capture complete stdout and stderr, wait for process completion, and require all of the following together:

- Normal process exit 0, no timeout, signal, capture failure or truncated stream.
- Exactly one complete strict UTF-8 JSON object on stdout, with no extra non-whitespace content; duplicate keys rejected; empty stderr for the expected success path.
- Expected implementation identity, result PASS, vertex_count 128, all seven exact named test outcomes, both canonical payload digests and all four labeled integrity entries matching the frozen artifact identities and digest bases below. Reject missing, extra or incorrect fields in this frozen result profile.
- For dual reconstruction, both independently captured results satisfy the contract, with identical semantic content apart from implementation identity.

Exit 0 alone is insufficient. Q1 reports that closed stdout can result in exit 0 in both runtimes; a full output device can result in Node exit 0 or Python exit 120. These are reported reviewer observations, not fresh execution in this addendum. Output transport failure, incomplete evidence, unexpected exit, malformed or absent success object means no accepted membership result. Do not map such failure to FALSE, INVALID_INPUT or NON_WORLD. The existing nonzero taxonomy (2 verification rejected; 3 invalid artifact; 4 operational failure) is bounded to implemented paths, not a guarantee for OS/runtime/output faults. A failure record is diagnostic only; lack of a valid failure record does not constitute success. Capture and acceptance are caller responsibilities; this addendum does not claim that 1.4 enforces the caller contract.

## W2-F03 — validation order

Python checks FSF/SG type and linkage, constructs exact CRPC points, computes and compares the seven membership assertions internally, then checks signed area, distinct vertices and Survey bounds before printing success. Node constructs CRPC points and checks type/linkage and geometry before computing membership assertions. Both authenticate frozen bytes before computation and emit their success object only after their respective checks. Internal computation order differs; neither source inspection nor seven fixtures establishes general mathematical equivalence or generic validity-before-computation. This is a frozen-instance observation, not authorization to reorder production code. If broader geometry input or stronger order guarantees become necessary, route a separately authorized revision. The historical proof's validity-before-membership claim is preserved as historical evidence.

## W2-F04 — raw artifact identities and trust separation

The following raw SHA-256 digests were recomputed from the six production files in the retained offline evidence ZIP, using their complete stored bytes; computed Git blob SHA-1 identities matched the corresponding repository objects retrieved at frozen Q1 commit. These are developer-recomputed cross-checks, not independent reviewer acceptance or newly enforced executable pins.

| Fixed filename | Bytes | Git blob SHA-1 | Raw SHA-256 |
|---|---:|---|---|
| SG_World_Space_Instance_0001_Adoption_Manifest.json | 1385 | 590fc537a32b7d336e7ad59b7257815e6e42acfa | 2fbdaf154e2bda53ade37cc8fafff06062801c11108c05f0e47c0b076b3326bb |
| SG_World_Production_SCPE_01.fsf-cjson.json | 10011 | 262e1741a3b9190a7e6424cc3c97e6d963da6ad1 | 3b56509dd1800b049420010b2d371636166c2caddc02e5cb4f72be44d42d1674 |
| SG_World_Ground_Definition_01.sg-cjson.json | 276 | e772c65a648a765178617d77e4fdfadb7ae02bfa | 1b11e99d8665d262758b6f3b7f250a552c32c70222a89ba3e089b8c68a7ddafc |
| FSF_World_SCPE_Production_Reference_0001.json | 583 | 0603abfda3413f4302441712bfd14ba40ea96782 | 8d4c8cf83d7e0f77da663628a54798e4a1ffb3124786673ece7014a10f45e88b |
| SG_World_Production_Conformance_Reconstruction_Proof_01.json | 1432 | c057dc98d5e3a7bbee13516424e96087d8125e81 | aae1afc5697f83a712681c83badde414815a518220971c7d75bf50a5f876eab2 |
| SG_World_Production_SCPE_01.integrity.json | 422 | 757be16b58704813e554662a9cf403e5e433068b | 39bfe6eb314832667c04da41c4b3f18f392cde3108e0f1031862cc0ada509300 |

Geometry canonical payload SHA-256 (10010 bytes): 013248a563f979c56bc34c7951cd542eb990e88c486d0bbbe8b2e9500ea54c54.
Ground canonical payload SHA-256 (275 bytes): 40fd371aa7239495f7c939f4c2b6ae9e50cdbaaa2282fe1b237bfa7bf7df2aca.
Reference and proof verified digests equal their raw digests. Exactly one terminal LF is the frozen storage envelope for geometry and Ground; no general trimming rule.

1.4 enforces six Git SHA-1 blob pins, raw manifest SHA-256 and four manifest digest checks. The raw geometry/Ground hashes are reported, not compared with independent raw SHA-256 constants by 1.4; the integrity record is protected by its Git blob pin and explicit linkage, not a separate enforced raw SHA-256 pin. Common-mode source pins are not independent provenance. Reviewers must obtain trusted commit-pinned sources and independently recompute bytes, not derive expected pins from untrusted supplied artifacts. Do not silently replace the adopted digest bases or claim new runtime enforcement.

## W2-F06 — byte identity versus explicit fields

Explicit checks include integrity target, canonical length, algorithm and digest; reference record identifier, artifact, governing FSF specification and digest; proof result and three artifact filenames; Ground type, format, model, specification, FSF lineage/specification, limit convention, expression op and reference leaf; geometry type, count, exact coordinates, signed area, distinctness and Survey bounds. Manifest digest values are consumed only after authentication.

Manifest record name, standing, record_state, adoption metadata, its nested filename/identifier fields, proof record name and historical conformance fields, integrity record name/status and reference serialization/status are not all separately asserted. Their exact values are protected by the fixed-byte pins. This is not generic schema validation, dynamic manifest resolution, or permission to accept an arbitrary self-consistent manifest. Historical PASS metadata is not fresh proof. Full polygon simplicity and generalized schema qualification are not claimed.

## W2-F07 — filesystem and environment

Supported scope: trusted, quiescent local Linux directory and trusted stable ancestor chain; fixed absolute normalized directory, six fixed regular-file names, readable files, applicable O_NOFOLLOW/O_NONBLOCK support. Source rejects symbolic aliases and nonregular fixed inputs, bounds descriptor reads and hashes/parses the same buffers. It does not enumerate the directory, prohibit all hard links, enforce an exhaustive inventory, require directory listing permission, or secure concurrent hostile ancestor replacement. Q1 reports accepted byte-identical hard links, extra files and search-only directory access; these are scope observations, not new executions here. Extra files are not trusted inputs. Do not run against attacker-controlled mutable trees or infer hostile filesystem containment. Prefer unprivileged disposable copies. A broader threat model requires separately qualified design.

## Scope and disposition

W2-F01–F04,F06,F07 documentary corrective dispositions submitted; independent acceptance pending. W2-F05/F08 are addressed in the companion evidence and lineage assessment. No executable revision, adopted record change, new operation, generalized verifier qualification or formal adoption. Reconstruction 1.4 remains frozen.
