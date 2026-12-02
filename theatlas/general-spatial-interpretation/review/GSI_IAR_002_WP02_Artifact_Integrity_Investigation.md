# WP02 — Spatial Ground Artifact Integrity Investigation

Baseline: 9901a08b70865142dec16a5c27c8a8ce61e9ccba. Investigation only; adopted artifacts unchanged.

Manifest blob 590fc537a32b7d336e7ad59b7257815e6e42acfa, integrity record 757be16b58704813e554662a9cf403e5e433068b and reference 0603abfda3413f4302441712bfd14ba40ea96782 were read. Integrity record explicitly specifies canonical UTF-8 bytes, length 10010. Python a6040796afef895a706235423984a9cb47bb620c and JS 53477fe114775d172fd01f7ed950a04179c11a8a hash raw geometry bytes before membership tests and raw Ground Definition bytes in output.

Independent SHA-256 computation in JS, ASCII input checked, standard abc test passed:

| Artifact blob | Raw length | Raw SHA-256 | SHA-256 excluding exactly one final LF |
|---|---:|---|---|
| 262e1741a3b9190a7e6424cc3c97e6d963da6ad1 | 10011 | 3b56509dd1800b049420010b2d371636166c2caddc02e5cb4f72be44d42d1674 | 013248a563f979c56bc34c7951cd542eb990e88c486d0bbbe8b2e9500ea54c54 |
| e772c65a648a765178617d77e4fdfadb7ae02bfa | 276 | 1b11e99d8665d262758b6f3b7f250a552c32c70222a89ba3e089b8c68a7ddafc | 40fd371aa7239495f7c939f4c2b6ae9e50cdbaaa2282fe1b237bfa7bf7df2aca |

Both final bytes LF (10); compact JSON stringify equals payload excluding LF. Both payload hashes match manifest. Geometry payload hash also matches reference and integrity record. Not full canonical serializer validation. Retrieval interrupted before independent reference-record and proof-record digest calculations. Neither reconstruction script executed; source inspection predicts geometry digest rejection. Claude's runtime failure remains reviewer evidence.

Next: verify remaining manifest hashes and exact raw blob bytes; inspect governing serialization and adoption records; reproduce both scripts on untouched copies and controlled payload copies. Propose explicit digest-basis contract and strict validation; no generic trim or silent rewrite of adopted artifacts. Preserve original evidence. No remediation authorized by this record. WP02 OPEN; WP01 remediated pending qualification; GSI adoption HOLD.
