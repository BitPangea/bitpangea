# Production geometry chord sweep — development evidence

Source: theatlas/spatial-ground/instance/production/SG_World_Production_SCPE_01.fsf-cjson.json, Git blob 262e1741a3b9190a7e6424cc3c97e6d963da6ad1, pinned at f0617dfa52bc362831017aebdd529f1611dc5739. Adoption manifest blob 590fc537a32b7d336e7ad59b7257815e6e42acfa identifies this artifact. Manifest SHA-256 not independently recomputed. Geometry validity inherited from adopted artifact, not requalified here.

Exact integer-scaled rational sweep: 128 vertices, 8128 unordered pairs, 1775 contained, 6353 not contained, 2660 exterior midpoints. Indices zero-based in source vertex order. All arithmetic exact; scale 10 verified for each coordinate. Collinear event clipping is represented by existing endpoints 0 and 1 plus in-range edge endpoints. Witness parameters are exact rational pairs, not necessarily reduced.

Claude reported 464 exterior-midpoint pairs; observed 2660. This is a numerical comparison, not a verified reproduction of the reviewer's exact fixture list. The sweep uses the same mathematical method as the earlier prototype, optimized for this artifact, not an independent implementation. No Ground membership API or canonical conformance tested. No adoption or upstream modification.

Run from this directory: node production-sweep.js path/to/source.json. Output includes all noncontained pairs and exact witnesses.
