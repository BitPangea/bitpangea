# Exact containment prototype — development evidence

Candidate proof baseline: 1d1999f56cb068dfee2079dd17aaaa355cfad3f5.

Executed JavaScript BigInt rational prototype: 45/45 expected outcomes matched. 15 synthetic fixtures, each with original, reversed Segment and reversed polygon order. Run with Node.js using `node containment.js` (the script throws on mismatch and prints results). No dependencies.

| Case | Expected | Actual |
|---|---|---|
| inside | TRUE | TRUE |
| inside reversed | TRUE | TRUE |
| inside polygon reversed | TRUE | TRUE |
| notch | FALSE | FALSE |
| notch reversed | FALSE | FALSE |
| notch polygon reversed | FALSE | FALSE |
| boundary | TRUE | TRUE |
| boundary reversed | TRUE | TRUE |
| boundary polygon reversed | TRUE | TRUE |
| partial overlap | FALSE | FALSE |
| partial overlap reversed | FALSE | FALSE |
| partial overlap polygon reversed | FALSE | FALSE |
| tangent outside | FALSE | FALSE |
| tangent outside reversed | FALSE | FALSE |
| tangent outside polygon reversed | FALSE | FALSE |
| vertex crossing | FALSE | FALSE |
| vertex crossing reversed | FALSE | FALSE |
| vertex crossing polygon reversed | FALSE | FALSE |
| notch floor | TRUE | TRUE |
| notch floor reversed | TRUE | TRUE |
| notch floor polygon reversed | TRUE | TRUE |
| rational | FALSE | FALSE |
| rational reversed | FALSE | FALSE |
| rational polygon reversed | FALSE | FALSE |
| zero | INVALID | INVALID |
| zero reversed | INVALID | INVALID |
| zero polygon reversed | INVALID | INVALID |
| domain | INVALID | INVALID |
| domain reversed | INVALID | INVALID |
| domain polygon reversed | INVALID | INVALID |
| bowtie | INVALID | INVALID |
| bowtie reversed | INVALID | INVALID |
| bowtie polygon reversed | INVALID | INVALID |
| collinear vertex | TRUE | TRUE |
| collinear vertex reversed | TRUE | TRUE |
| collinear vertex polygon reversed | TRUE | TRUE |
| backtrack | INVALID | INVALID |
| backtrack reversed | INVALID | INVALID |
| backtrack polygon reversed | INVALID | INVALID |
| outside | FALSE | FALSE |
| outside reversed | FALSE | FALSE |
| outside polygon reversed | FALSE | FALSE |
| vertical | FALSE | FALSE |
| vertical reversed | FALSE | FALSE |
| vertical polygon reversed | FALSE | FALSE |

Limitations: one implementation only; synthetic fixtures only; prototype scalar parser is not FSF-CJSON validation; no operational failure injection, production World polygon test, independent oracle or resource qualification. Validation catches exceptions as INVALID in this prototype; this is not acceptable as a production outcome taxonomy. No canonical operation, membership result or adoption is established. Independent review and owner clarification remain open.
