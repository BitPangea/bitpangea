# Spatial Ground — Frozen Reconstruction 1.4 Q2 contract clarification

**Standing:** Founder-authorized documentary correction; independent corrective recheck pending. WP02 accepted PASS WITH OBSERVATIONS within the frozen-instance scope. This clarification supplements, and does not replace, the original draft verification contract or Q1 addendum. No new verifier adoption, operation, schema, canonical geometry or Specification change.
**Source checkpoint:** 0703e553392c38230e568fa506731047279b0d16
**Q2 independently reviewed source:** 4043b521d72529da918f9a6ab484c821f9e9c1a7
**Q2 Founder decision:** bd8fa1df4f5be69fc85ca6e08e9540f526a27c1a
**Q1 contract addendum blob:** 00af635465bf19667b4bfe08b42d4dcf9c64c0b9
**Frozen implementations:** Python 53a12624a8caa529af4e638ca85e8d43b79940da; Node 8fa469ce3cc864bcf47abb93a0d429dd21921d38.

## Q2-N04 — Membership assertion mismatch classification

Direct inspection of the unchanged Python 1.4 source, lines 8, 172 and 188–196, confirms that a mismatch between computed and expected membership assertions raises ReconstructionError, which reaches the generic Exception handler. The handler writes a diagnostic FAIL record with category OPERATIONAL_FAILURE to stderr and exits 4.

Direct inspection of the unchanged Node 1.4 source, lines 107–114, confirms that a mismatch raises a generic Error, which is neither VerificationError nor InvalidArtifact, SyntaxError or TypeError. The catch handler selects OPERATIONAL_FAILURE, writes a diagnostic FAIL record to stderr and sets exit code 4.

Thus the implemented exit-4 category includes a reconstruction assertion disagreement as well as certain operational faults. This is a description of the frozen implementation's reporting taxonomy, not a claim that every assertion disagreement has an operational root cause. It is not a new spatial classification or a normative definition of OPERATIONAL_FAILURE for other systems. If observed, reject the reconstruction, retain the diagnostic evidence, and investigate the disagreement rather than infer a membership result. Neither FALSE, NON_WORLD nor INVALID_INPUT may be substituted for failed reconstruction evidence.

The mismatch branches precede success emission in both candidates. Under ordinary functioning output capture, these paths do not emit a success record. The existing output transport limitations still apply; do not promise diagnostic delivery under OS/runtime/output faults. The caller must reject absent, malformed, incomplete or inconsistent records.

Q2 identified these branches by source inspection, not an end-to-end mismatch execution. The pinned production bytes reproduced all seven expected outcomes in both implementations. No pin bypass, artificial expected-result mutation, executable change or fresh mismatch execution is authorized or claimed. Existing exit-3 coverage limitations likewise remain unchanged.

## Q2-N05 — Parsed result equivalence, not byte parity

Python 1.4 line 183 emits compact success JSON with sorted keys; failure records at lines 189, 192 and 195 use default JSON spacing. Node 1.4 lines 110–114 emit compact JSON using insertion order. Whitespace and object member order can differ even where the parsed results agree.

The Q1 addendum's requirement of identical semantic content is explicitly interpreted as follows for frozen dual reconstruction:

1. Capture each process's complete stdout, stderr and actual exit status separately. Apply every existing Q1 addendum acceptance condition independently to each result, including normal exit 0, complete strict UTF-8 single JSON object, duplicate-key rejection, empty stderr, exact expected implementation identity, PASS status and complete expected fields.
2. After validating each implementation identity, exclude only that identity field from the positive comparison. Compare the remaining parsed JSON values recursively: identical object key sets and corresponding values independent of key order, identical array lengths and order, and matching expected scalar types and values. No string/number/Boolean coercion, ignored unknown fields, or missing-field equivalence is permitted. In this fixed result profile the numerical vertex count must have the expected integer value 128; exact digest and membership strings must match.
3. For expected negative scenarios, compare actual exit status, absence of stdout and the complete parsed diagnostic object against the expected category and result. No semantic membership result is accepted from a failure record. Diagnostic transport failures remain failures of acceptance regardless of process exit.
4. Preserve original captured byte streams and their evidence hashes without reserialization. A parsed comparison does not require, demonstrate or imply identical stdout/stderr bytes across languages.

The distinction concerns verifier reporting only. It does not relax byte-level identity checks, canonical payload digests, frozen LF storage envelopes or FSF-CJSON-1.0 and SG-CJSON-1.0 canonical artifact rules. The accepted production geometry and historical metadata remain unchanged.

## Evidence and disposition

GB3 Q2 report §3 and §5, findings Q2-N04 and Q2-N05, independently reproduced the frozen candidates under the stated Linux non-root environment and identified the reporting observations. Original reviewer report SHA-256 090787d4175de40b5a891f2a4ebadd777b6bd4ca93c25add4d890b18946f6f16; original raw evidence archive SHA-256 8df2f46ef10d533781ae7b9f7568fe38ec68a32e502eeec83519b14c81d0ac1d. Exact original reviewer deliverable repository preservation remains outstanding.

Q2-N04 and Q2-N05 documentary dispositions submitted for targeted independent recheck. Neither changes the accepted WP02 runtime scope nor establishes new executable enforcement. No new runtime test was performed for this clarification. Reconstruction 1.4 remains frozen; no Reconstruction 1.5. Formal GSI adoption HOLD.
