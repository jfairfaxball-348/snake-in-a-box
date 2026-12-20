# A 240-edge upper bound for snakes in the nine-dimensional hypercube

**Current result (registered 19 December 2026):** `Snake240.snake_9_upper` is an unconditional Lean theorem: every induced path in Q9 has at most **240 edges (241 vertices)**. The maximum is not determined. Leaps in Bounds [listed 191–247](https://leapsinbounds.org/constants/snake-in-the-box-9/) on 15 December 2026; this development improves that listed upper bound by seven edges. This is a comparison with the checked record table, not an independently adjudicated priority claim.

**Registered in Palomar:** [PALOMAR-2026-12-19-000064, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000064&version=1), from commit `c82539f1b4ab08151f05191d321646c2e4a8e94e`.

**Paper:** [A 240-edge upper bound for snakes in the nine-dimensional hypercube](papers/240-upper-bound-proof/240-upper-bound-proof.pdf) ([source and checker](papers/240-upper-bound-proof/)).

See the [formal project README](formal/README.md), [S009 proof architecture](research/S009_OPERATION_JOINT_FACE_CLOSURE.md), [S025 certification](research/S025_OPERATION_FINAL_KERNEL_GATE.md), [S026 submission handover](research/S026_OPERATION_PALOMAR.md) and [metadata](formal/formalization.yaml).

**Verification:** full Lake build, independent headline axiom audit, Lean default kernel, NanoDa and con-ron all passed at `4456495bf6092115304f8c36b7d942a6a57548c3` ([run 49649149566](https://github.com/jfairfaxball-348/snake-in-a-box/actions/runs/49649149566)). Palomar separately checked the registered commit with the same three kernels, and its automated review identified no problems. None of this is independent human review. Apache-2.0 applies to this project's original material; vendored Leaps in Bounds material retains its [MIT notice](formal/LeapsInBounds/UPSTREAM_LICENSE.txt).

## Historical research archive

The following is the contemporaneous session history, including superseded provisional claims and earlier objectives. Current status is given above.

An independent mathematical and computational research programme led by John Fairfax-Ball, launched 15 December 2026.

## Objective

Determine or improve bounds for the maximum length s(n) of an induced path in the hypercube Q_n. Our initial flagship target is Q_9, the smallest dimension whose maximum is unresolved in the literature checked at launch. Construct a 192-edge snake (193 vertices), or improve the reported upper bound of 247; ultimately determine s(9).

Q_n has vertices 0,...,2^n-1 and adjacency popcount(u XOR v)=1. A snake is an ordered list of distinct vertices with adjacency exactly between consecutive entries. Length always means edges (vertex count minus one). A coil is an induced cycle; its length is both its edge and vertex count. A snakepit is an induced linear forest, not necessarily a single path.

## Launch baseline (external, not yet independently reproduced)

| Dimension | Snake edges | Status |
|---|---:|---|
| 1 | 1 | exact |
| 2 | 2 | exact |
| 3 | 4 | exact |
| 4 | 7 | exact |
| 5 | 13 | exact |
| 6 | 26 | exact |
| 7 | 50 | exact |
| 8 | 98 | exact |
| 9 | 191 | lower bound |
| 9 | 247 | upper bound reported with Lean certificate |

Sources: [live record table](https://www.minortriad.com/snake/), [Leaps in Bounds Q9](https://leapsinbounds.org/constants/snake-in-the-box-9/). Refresh at each major checkpoint. A 192-edge Q9 coil is already known; it is NOT a 192-edge snake.

## Workstreams

- L — constructive lower bounds: record seeds, endpoint pivots, snakepit surgery, inverse construction, constrained face interfaces.
- U — exact and upper bounds: induced-degree constraints, connectedness, symmetry, complement-shell inequalities, SAT/IP, verified UNSAT proofs.
- T — general theory: structural lemmas, layer gluing, density and asymptotics.
- V — independent verification: small exact benchmarks, witness validation, provenance, formal proof.

Start with [AGENTS.md](AGENTS.md), [NEXT.md](NEXT.md), [research/BASELINE.md](research/BASELINE.md) and [research/ROADMAP.md](research/ROADMAP.md). See [research/LOG.md](research/LOG.md) for session history. Store machine-readable witnesses in certificates/, implementations in src/, tests in tests/, and dated evidence in experiments/.

No new record or proof is claimed at bootstrap. Reproduction, original results and conjectures are separate. Prefer portable certificates, bounded reproducible experiments and mathematical progress over indefinite brute force.

## S003 research checkpoint (15 December 2026)

External record remains 191–247. A self-contained paper derivation in [Operation Parity Lock](research/S003_OPERATION_PARITY_LOCK.md) gives the provisional upper bound 243, pending independent audit and formal verification. Do not claim an externally certified record. See [theorem register](research/THEOREM_REGISTER.md), [master findings](research/MASTER_FINDINGS.md), [open questions](research/OPEN_QUESTIONS.md), [corrections](research/CORRECTIONS.md), and [S004 prompt](NEXT.md).

## S004 research checkpoint (15 December 2026)

S003 <=243 survived a fresh proof audit. [S004](research/S004_OPERATION_INDEPENDENT_LOCK.md) now derives <=242 edges using an exact integer local-weight certificate, independently checked by [verification script](research/verification/verify_s004.py). External bounds remain 191–247. No Lean kernel run or external acceptance; full Hashimoto preprint unavailable. Next target is <=241; see [NEXT.md](NEXT.md).

## S005 research checkpoint (15 December 2026)

[S005](research/S005_OPERATION_RESIDUAL_CAPACITY.md) independently rechecks S004's arithmetic and establishes a new repository upper bound of 241 edges using a parity-separated local integer certificate. [Standalone verifier](research/verification/verify_s005.js) checks 122714 local profiles and positive dual margin 384611. Pending independent geometric review, Lean formalization and external acceptance; external bounds remain 191–247. Next target <=240; see [NEXT.md](NEXT.md).

## S006 research checkpoint (15 December 2026)

[S006](research/S006_OPERATION_OPPOSITE_PARITY.md) independently confirms S005 arithmetic and geometry (no flaw found) and compresses the certificate to 3369 final checks. Opposite-parity residual tightened to 488 (468 at distance >=5); both distance cases still have exact integer local aggregate models, not snakes. No <=240 proof. External record remains 191–247; no Lean kernel or external acceptance. See [NEXT.md](NEXT.md).

## S007 research checkpoint (15 December 2026)

[S007](research/S007_OPERATION_SQUARE_HANDSHAKE.md) reproduces S005/S006 arithmetic, removes C entirely and derives a 3-face closure capacity and square-edge handshake excluding both S006 aggregate models. A stronger exact interval model survives but fails individual-port saturation. No <=240 proof. Repository research bound remains 241; external 191–247, no Lean kernel or external acceptance. [Exact verifier](research/verification/verify_s007.js); [next session](NEXT.md).

## S008 research checkpoint (15 December 2026)

[S008](research/S008_OPERATION_PORT_SATURATION.md) adds a high-high unowned-square charge, exact companion-pair capacity and dense/empty fibre capacity. Two exact separating models show that square counts and closure can coexist without enough companion pairs, and directed square types can coexist without closure. No <=240 proof; repository research bound 241, external 191–247, no kernel/external acceptance. [Verifier](research/verification/verify_s008.js); [next session](NEXT.md).

## S009 frozen publication candidate (15 December 2026)

[Operation Joint Face Closure](research/S009_OPERATION_JOINT_FACE_CLOSURE.md) establishes the repository candidate **s(9)<=240 edges** by shared-opposite owner separation, four-direction closure and an exact integer certificate (31454 profiles; 5940>440, margin 5500). Independently executed [JS](research/verification/verify_s009.js) and [Python](research/verification/verify_s009.py) checks. External record 191–247; no Lean kernel or external acceptance. Final dedicated reduction session completed; stop reductions and proceed to [publication handover](research/PUBLICATION_HANDOVER.md) and [S010](NEXT.md).

## S010 same-parity checkpoint (15 December 2026)
[S010](research/S010_OPERATION_SAME_PARITY_CLOSURE.md) independently reproduces S009 (31454 profiles, margin 5500); no <=239 proof. New endpoint leaf incidence <=4, same-parity owner/closure and marked-extra matching cuts; [exact rational witness](research/verification/verify_s010.js) remains feasible in local relaxation, not a snake. Owner authorizes continuation; S009 <=240 and publication handover remain separate, no Lean/external acceptance. [Next](NEXT.md).

## S011 lateral transport checkpoint (15 December 2026)
[S011](research/S011_OPERATION_LATERAL_TRANSPORT.md) proves double-cheap extra-site exclusivity and three parity cuts, excluding S010's exact witness. Stronger exact local aggregates survive both endpoint cases (46/47 profiles); [verifier](research/verification/verify_s011.js). Conditional leaf-linked three-face transport opens next route. No <=239 proof; S009 <=240 and publication handover unchanged, no Lean or external acceptance. See also [Hashimoto comparison](research/PRIOR_ART_HASHIMOTO.md). [Next](NEXT.md).

## S012 final exploratory checkpoint (15 December 2026)

[S012](research/S012_OPERATION_LEAF_LINKED_CLOSURE.md) excludes both S011 aggregates using new leaf-linked square-role and pure-target incidence constraints. Corrected expanded relaxation remains exactly feasible in both endpoint cases (46/40 profiles, denominators 488484/2237735). Independent [JS checker](research/verification/verify_s012.js) and [witness data](research/verification/s012_witnesses.json); a discovery-matrix high-high charge error was caught and discarded. No <=239 theorem. Owner stopping rule now applies: freeze S009 <=240 for independent formal audit and publication preparation, S005 <=241 fallback. No Lean/external acceptance, external record 191–247. [S013](NEXT.md) has no further reduction objective.

## S014 kernel closure (15 December 2026)
[Report](research/S014_OPERATION_KERNEL_CLOSURE.md): successful Lean arithmetic semantic bridges and pilots (degrees 1/2 and small degree 9), three exact checkers agree. Geometry cache works; prefix type error isolated and patched. Full theorem not yet kernel-verified; [working manuscript](research/MANUSCRIPT_240.md), [next](NEXT.md). No external submission.


## S015 checkpoint
S014 full arithmetic matrix and prefix/first four moments passed Lean at e8843204be3409642b376b8562966514b4faca91. S015 stages generated source integration and new moment and summation modules (pending CI); see [report](research/S015_OPERATION_GEOMETRY_BRIDGE.md) and [NEXT](NEXT.md). No unconditional theorem or external acceptance yet.


## S016 checkpoint (15 December 2026)
S015 run 49612575813 arithmetic succeeded (three exact checkers and generator byte equality); geometry failed in Moment/Sum after successful prefix and shell. S016 implementation d28dab0fd585ae22859df302a0cb72afc34cbf88 repairs those modules and stages endpoint parity, mark <=1 and non-isolated complement lemmas. S016 run 49613904081 completed success for both jobs at d28dab0fd585ae22859df302a0cb72afc34cbf88. Geometry 152790409618: prefix, Shell, Moment and Sum built successfully; endpoint_parity, endpoint_mark_le_one, complement_degree_pos, emptyPairs_partition_count, squareCount_eq_unordered, two_mul_squareCount, sum_squareCount, falling_shell, pooled_M, sum_edge_cancel and sum_dual all reported only propext, Classical.choice, Quot.sound. Arithmetic 152790410335 passed all checker, pilot, and generated-source comparison steps. These are verified components, not a proof of the unconditional headline. Index-based q cap and directional incidence proof route documented in [S016](research/S016_OPERATION_LOCAL_GEOMETRY.md). Full geometry and unconditional headline remain open; no external acceptance.


## S017 checkpoint (15 December 2026)
S016 exact-SHA success reconfirmed. S017 implementation 543fa72c15ba0880f2d4b73060f7736f125c43aa stages pooled_all_moments, actual sorted complement-neighbour profiles, mapped sums, actual edge cancellation and square-port symmetry. Focused CI run 49615424176 geometry 152795927100 pending at closeout, arithmetic 152795929902 skipped intentionally; new declarations are not yet kernel-certified. [S017 report](research/S017_OPERATION_PROFILE_REALIZATION.md) records a shorter adjacent-leaf exclusion by a closed S subset of at most 72 vertices (paper-level), remaining geometry and exact verification gaps. No headline, Comparator or external acceptance. S009 and S005 unchanged.

S017 run 49615424176 geometry 152795927100 completed SUCCESS at 543fa72c15ba0880f2d4b73060f7736f125c43aa; logs pin SHA and show Lake build success (2766 jobs, 18:31:07Z). pooled_all_moments, profile_perm, profile_length, profile_mem, profile_multiplicity, profile_sorted, profile_map_sum, actual_edge_cancel, squarePorts_flip all report only propext, Classical.choice, Quot.sound. Arithmetic 152795929902 intentionally skipped. No rerun needed for unchanged code. Actual profile multiplicity-to-filtered-finset count and ks specialization, remaining geometric inequalities, headline, full Lake build and Comparator remain open.


## S018 checkpoint (15 December 2026)
S017 exact-SHA geometry success reconfirmed. S018 corrected implementation 500496797c81a01e97c5475937271f221854b1c5 adds actual multiplicity/cardinality, degree-sum and directional overlap/square incidence proofs in Snake240Profile.lean. Geometry run 49617991263 job 152805248552 in progress at inspection, arithmetic 152805251082 skipped; initial run 49617876141 cancelled. No new declarations certified until exact-SHA log check. [S018 report](research/S018_OPERATION_DIRECTIONAL_INCIDENCE.md) gives next balance and subset incidence route. q range, adjacent leaves, balance, nonleaf and interval cuts, structural owner/transport geometry, actual localOK, headline, full Lake build and Comparator remain open. S009/S005 unchanged, no external acceptance.

S018 run 49617991263 geometry 152805248552 completed SUCCESS at 500496797c81a01e97c5475937271f221854b1c5. Logs pin SHA and show Lake build success (2766 jobs, 18:43:39Z). count_indicator reports propext and Quot.sound; profile_count_card, profile_ks, profile_count_directional, squarePorts_inter, squarePorts_overlap and squarePorts_sum report only propext, Classical.choice, Quot.sound. exteriorDirs_card compiled in the same module. Arithmetic 152805251082 intentionally skipped. Initial run cancelled; no rerun of full arithmetic matrix. These seven audited declarations are now verified, not merely staged; local balance, q cap, adjacent-leaf exclusion, nonleaf and interval inequalities, structural geometry, headline and Comparator remain open.


## S019 checkpoint (15 December 2026)
S019 implementation 269391de3fa1305554d52282385db9748cfc8422 stages nine audited actual directional-incidence declarations including actual_directional_balance and squarePort_nonleaf in Snake240Profile.lean. Initial 250ce379b99440907055d70c173d50caeee5730d run 49621918144 geometry 152819235600 cancelled; arithmetic 152819235954 succeeded. Latest run 49622040715 geometry 152819864355 and arithmetic 152819863008 in progress at inspection. No new Lean declaration certified yet. The geometry-only message token did not match the existing S017 profile gate, so the small arithmetic smoke job was inadvertently repeated; no full degree matrix rerun requested. No headline or Comparator. S009 and S005 unchanged. See [S019 report](research/S019_OPERATION_INCIDENCE_CLOSURE.md).

## S020 endgame checkpoint (15 December 2026)
[S020 report](research/S020_OPERATION_ENDGAME.md): bulk implementation c8d0f715596db4e35c47ef399d843e63dbc6520f stages ordinary profile admissibility, active-direction q cap, degree-two owner geometry and A endpoint injection, marked C exclusion, generic interval cuts, pure-source laterals and triple-family cap, plus a conditional final interface naming all six remaining structural sums. Run 49627084754 geometry 152837735358 FAILED at profile step (prefix, shell, moments, sum succeeded), arithmetic skipped. Individual permitted-axiom reports are not a complete successful module build; last fully successful profile checkpoint remains S018. Latest fixes await CI. Remaining G1–G5 shared-opposite packing and pure closure transport/exception counting, successful compilation, unconditional headline, full Lake and Comparator. No change to S009/S005 or arithmetic matrix; no external submission, no licence decision. See NEXT.md.


## S021 structural-lock checkpoint (15 December 2026)
Code pin `8b9284939a134661f4576cfb87a03d30561610c1`. S020 conditional contradiction, local admissibility, and interval interface now report permitted axioms in exact run 49631064913, geometry 152851972320, despite overall failure. Individual S021 companion, shared-base, pure target, isolated capacity, finite transport and diagonal-hit lemmas report permitted axioms. G1–G4 joint owner packing and global transport, G5 explicit indicator repair, and back-port isolation are staged; full global cuts not yet certified. Remaining closure: column forest and endpoint injection, four-set transport and exact sum; then unconditional Solution, full Lake and official Comparator. See [S021 report](research/S021_OPERATION_STRUCTURAL_LOCK.md) for precise logs. S009 and S005 unchanged.


## S022 — Final Assembly (2026-12-15)
Independent unconditional Solution and all six structural sum proof candidates now exist at code checkpoint `22b03643d6218e81a1738652b58ad05c55b40eb7`. The owner-cut errors from S021 have source repairs; closure includes canonical isolated triples, actual four-set overlap, double-column index capacity, endpoint recovery and exact transport. Full kernel/axiom/Comparator certification remains pending; do not advertise the 240-edge bound as formally certified. Arithmetic and S009/S005 preserved. See [S022 report]( https://github.com/jfairfaxball-348/snake-in-a-box/blob/main/research/S022_OPERATION_FINAL_ASSEMBLY.md ).


## S023 — Kernel Acceptance (15 December 2026)
Bulk compiler repairs at `67bffcad2923ad9b3b376d95b32ee3e63655143c`. Prior geometry run 49644797261 failed; full run 49644883549 cancelled before axiom audit and Comparator. New bounded run 49646707957 arithmetic passed; geometry and full run 49646707761 pending at report. All six sums remain source candidates until successful module and independent Solution build. No certified headline or external acceptance. S009, S005 and S014 unchanged. See research/S023_OPERATION_KERNEL_ACCEPTANCE.md and NEXT.md.


## S024 — Acceptance Gate (15 December 2026)
Recovered S023 exact CI: arithmetic succeeded; geometry 49646707957 and full certification 49646707761 failed at the same three Profile sites (3548, 3844, 4400); independent headline audit and Comparator skipped. Owner packing and G1–G5 report permitted axioms, but module certification failed; downstream closure recovery sorryAx is not permitted. S024 source commit `4456495bf6092115304f8c36b7d942a6a57548c3` patches all three direct errors without altering mathematical bounds or assumptions. Exact new bounded run 49649149558 and full certification run 49649149566 in progress at inspection. Unconditional 240-edge theorem is NOT yet kernel-certified. Preserve S009, S005 and verified S014 arithmetic. See [S024 report](https://github.com/jfairfaxball-348/snake-in-a-box/blob/main/research/S024_OPERATION_ACCEPTANCE_GATE.md) and NEXT.md.


## S025 — Final Kernel Gate (15 December 2026)
Bounded run [49649149558](https://github.com/jfairfaxball-348/snake-in-a-box/actions/runs/49649149558) completed successfully at proof-source `4456495bf6092115304f8c36b7d942a6a57548c3`: all six structural sums compile, and the five bridge/assembly declarations audited in the geometry log report only propext, Classical.choice, Quot.sound. Arithmetic reproduced 31,454 profiles and margin 5,500. Full certification run [49649149566](https://github.com/jfairfaxball-348/snake-in-a-box/actions/runs/49649149566) remains active at inspection; headline build, independent axiom audit and Comparator acceptance not yet established. No proof-source changes, no new bound, no publication or licence decision. See [S025 report](https://github.com/jfairfaxball-348/snake-in-a-box/blob/main/research/S025_OPERATION_FINAL_KERNEL_GATE.md) and NEXT.md.


## S025 final acceptance (15 December 2026, 21:53 UTC)
**Unconditional theorem internally certified:** `Snake240.snake_9_upper`, every induced path in Q9 has at most 240 edges (241 vertices). Accepted immutable proof-source SHA: `4456495bf6092115304f8c36b7d942a6a57548c3`. [Full certification run 49649149566](https://github.com/jfairfaxball-348/snake-in-a-box/actions/runs/49649149566), job 152916808343, completed SUCCESS. Complete 139,833-character log (1554 lines) retrieved; exact checkout SHA, Lean 4.36.0 and Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842 confirmed. Full Lake build: 2801 jobs, success at 21:27:19 UTC. Independent headline audit at 21:27:27: exactly propext, Classical.choice, Quot.sound, no other axiom. Comparator: con-ron accepted 14868 declarations (--verified) at 21:37:29; NanoDa accepted at 21:42:26; Lean default kernel accepted at 21:53:02; final message “Your solution is okay!”. [Certification log artifact 16932384882](https://github.com/jfairfaxball-348/snake-in-a-box/actions/runs/49649149566/artifacts/16932384882), SHA256 13842315b6158ce92d61695ea8da5567e97425a48fed5a8ffdbbdcdc6af89767. Bounded run 49649149558 also passed at same SHA. No further mathematical repairs required. This is successful internal multi-kernel certification, not external registry or human acceptance. Repository remains private; release, licence, submission and updated novelty claims require owner review. S009/S005/S014 preserved.


## S027 — lower-bound workstream (17 December 2026, branch `s027-lower-bound`)
Owner-authorized lower-bound research. No new lower bound: s(9) >= 191 unchanged (Orland et al. 2026). [Report](research/S027_OPERATION_PROJECTION_LIFT.md):
- Projection Theorem: Q9 snakes are equivalent to simple Q8 paths with a doubled set that every chord crosses an odd number of times.
- Exact symmetric-class values for low dimensions: snake ansaetze lose by Q7; coil doubling is lossless for Q4-Q7.
- Exact local-optimality certificates for the record 191, the 192-coil and all 100 Beam-Anchor 190s.

Code and logs are in [research/verification/s027](research/verification/s027/). The upper-bound result above is unchanged.

## S028 — strategy review (18 December 2026, branch `claude/elegant-newton-u4d93r`)
Owner decision: pursue the exact value of s(9) by mathematics, not large computer searches. The method is a calibration ladder: human proofs by contradiction in Q5, Q6 and Q7, where the answer is known, then a test of whether the argument scales to a 192-edge Q9 snake. Work toward s(9) <= 191 is authorized as a separate track. No new bound. [Report](research/S028_OPERATION_STRATEGY_REVIEW.md) proves three barriers any such argument must pass:
- **B1 capacity:** per-subcube maxima can never exclude the next length.
- **B2 cycle unions:** Q_n contains induced 2-regular sets of 2^(n-1) vertices, so local arguments must use acyclicity or connectivity.
- **B3 coils:** s(9) = 191 would force c(9) = 192 and a snake-coil gap of 0, as in Q4 and Q5.

`main` and the upper-bound result are unchanged.

## S029 — calibration ladder (18 December 2026, branch `claude/gifted-galileo-2s2mk6`)
No new bound: 191 <= s(9) <= 240 (repository). The listings were refreshed on 18 December 2026: Leaps in Bounds shows 191–247, and minortriad shows snake 191 and coil 192. [Report](research/S029_OPERATION_CALIBRATION_LADDER.md):
- **Q5:** s(5) <= 13 and c(5) <= 14, proved by hand (Huang's bound in Q4, a counting identity and a 10-row table).
- **Q6:** s(6) <= 26 and c(6) <= 26, proved with computer-assisted lemmas at the Q5 level only. These are the exact Q5 linear-forest maxima, the extremal classes, and a 463-configuration certificate built from named deduction rules. There is no Q6 search. The case c = 2 also has a human certificate.
- **Scaling (barrier B5):** the method works only when the cube is at capacity. A 192-edge snake in Q9 leaves 63 opposite-parity slots against a demand of 6 per crossing, so the argument gives necessary conditions only. The Q7 rung was not achieved; its blockers are recorded.

S030 followed (below).

## S030 — forest recursion (18–19 December 2026, branch `claude/hopeful-bohr-v0xr3q`)
No new bound: 191 <= s(9) <= 240 (repository). [Report](research/S030_OPERATION_FOREST_RECURSION.md):
- **Linear-forest theory:** the projection lemma for induced linear forests, a defect identity (the saturation rule), and a recursion R_n(k) that bounds Λ_n(k). Capacity counting alone gives s(9) <= 250.
- **Unconditional barrier:** linear forests with many components fill Huang's bound exactly; a partition of Q4 into two 2-component linear forests lifts to 2^(n−1) vertices in every Q_n. Hence no counting refinement of the projection method can prove s(7) <= 54, s(8) <= 110 or s(9) <= 222. A proof of s(9) <= 191 must use structure beyond linear-forest capacity.
- **Q5 and Q6:** Λ5(1..3) <= 14, 14, 15 proved by hand, and s(6) <= 26, c(6) <= 26 via a classification-free Q5-level certificate (5,385 leaves) whose inputs are all human. The Q6 rung is not yet fully human; the Q7 rung was not achieved and its blocker is recorded.
- **Q9 at 192 edges:** necessary conditions only, plus a new Huang-slack augmentation lemma that does not close.

Code and logs are in [research/verification/s030](research/verification/s030/). S031 followed (below).

## S031 — rigid halves (19 December 2026, branch `claude/adoring-hypatia-1p8f5p`)
No new bound: 191 <= s(9) <= 240 (repository). The listings were refreshed on 19 December 2026 and are unchanged: Leaps in Bounds shows 191–247, and minortriad shows snake 191 and coil 192. [Report](research/S031_OPERATION_RIGID_HALVES.md):
- **Q5:** the 14-vertex snakes with a single-use letter are classified by hand (four classes). With the computer-checked letter-once lemma, this gives S029's 4-orbit classification.
- **Q6:** Lemma W (a 2-colouring obstruction on a fixed 20-vertex graph) gives a **fully human** proof that no 27-edge snake or 28-coil of Q6 has a coordinate with two crossings. With S029/S030, every case c <= 2 of the Q6 rung is human. The case c = 3 reduces by hand to 24 labellings, which are checked exhaustively. The case c = 4 is still computer-assisted at the Q5 level, so the Q6 rung is **not yet fully human**.
- **Q7:** the c = 1 case is not proved. Its counting ledger has a free parameter, and rigidity collapses (9 free O-slots). An owner-approval request for a Q6-level computation is recorded with a size estimate; it was not run.
- **Q9 at 192 edges:** a new spectral criterion (the Huang-square lemma: ρ(D_H + A(Γ_H)) >= n whenever |H| > 2^(n−1)) shows that a 193-vertex snake admits no 64-vertex exterior set keeping that radius below 9. So s(9) <= 191 reduces to an exterior-packing lemma, which counting cannot supply. This does not close.

Code and logs are in [research/verification/s031](research/verification/s031/). S032 followed (below).

## S032 — pick and glue (19 December 2026, branch `claude/happy-hamilton-h8w4gd`)
No new bound: 191 <= s(9) <= 240 (repository). The owner launched this session as "Run s033"; it executes the S032 prompt that was in `NEXT.md`. [Report](research/S032_OPERATION_PICK_AND_GLUE.md):
- **Q5:** the letter-once lemma now has a hand proof, so the classification of the 14-vertex Q5 snakes (four classes) is **computer-free**.
- **Q6:** every case c <= 2 and every Q5 input is human. The case c = 3 is reduced to a precise "partner rule" (all 24 surviving pairs join the same pair of crossings by both inner paths, hence glue to a cycle). That rule is computer-checked, and its hand proof is open. The case c = 4 is still computer-assisted, so the Q6 rung is **not yet fully human**.
- **Q7:** W-type rigidity (no free O-slots) is possible only for c >= 4. At c = 4 it occurs in exactly six placements of the crossings, each leaving a 36-vertex W inside P. The c = 1 case is not proved.
- **Q9 at 192 edges:** the Huang-square criterion has an exact local calculus (row-sum identity, Rayleigh budget, singleton loads, and a weighted certificate for isolated additions). It proves two exact limitations of the exterior-packing route: isolated additions are packing-limited, and S009's aggregate moments cannot force low-degree exterior vertices. It also identifies the structure that escapes both limits, **clean ladders** (translates of snake segments, every row <= 5). This does not close.

Code and logs are in [research/verification/s032](research/verification/s032/). The next session is [S033](NEXT.md).

## S033 — every dimension (19 December 2026, branch `claude/intelligent-feynman-1m1n9c`)
This is the first session under the owner's general-theory goal: statements for every n, with s(9) as calibration only. No new bound: (U), a constant below 1/2, is open and so is (L), whose best constant stays 17/48 (Taylor). [Report](research/S033_OPERATION_EVERY_DIMENSION.md), [prior-art baseline](research/PRIOR_ART_ASYMPTOTICS.md):
- **Moment identities in every dimension:** S009's exterior identities hold in Q_n for every vertex set (Theorem 1). For snakes, Σ M = (n² − 9n + 12)(2^(n−1) − s) + 4. The deficit equals the excess exterior degree divided by 2(n − 2).
- **Component-blind barrier:** Q4 splits into two induced 8-cycles, and their parity product H_n is a 2-regular induced subgraph with exactly 2^(n−1) vertices. Every exterior vertex of H_n has the same profile, and H_n satisfies every moment identity of a coil (minus one vertex, of a snake) and the component-blind part of the Byrnes–Harley–Spinu LP. Any proof below Huang's bound must therefore use connectivity or component length quantitatively.
- **Spectral complement theorem:** for Δ(S) ≤ 2, every exterior component has Huang spectrum in [−2, 2] ∪ {±√n}, and the deficit is the total multiplicity of √n. Each exterior component is either cyclotomic (maximum degree ≤ 4) or contains a vertex of exterior degree ≥ √n. So (U) is equivalent to: every snake's exterior carries a positive fraction of eigenvalues √n.
- **Huang-square augmentation** (weights (1, n − 5)) now holds in every n, but a Hamming bound caps it at deficit 2^n/(n + 1). That cap is already too weak at n = 8 and n = 9.
- **Taylor's construction abstracted:** a layered joining lemma, with the limit that layering cannot beat its base dimension. Five tips are necessary for his scheme once m ≥ 8. A merge-loss calibration places Snevily's conjectured 3/8 and the Q7–Q9 coil records at loss 2 per 8-cycle and Taylor at 7/3.
- **Open:** the rigidity conjecture (an exact-half 2-regular set is all 4-cycles or all 8-cycles; the 4-cycle half of the complement statement is proved) and its stability version, which would give (U) for coils.

Code and logs are in [research/verification/s033](research/verification/s033/). The S034 prompt was in NEXT.md at the S033 close.

## S034 — long cycles (19–20 December 2026, branch `claude/modest-cray-ltsoex`)
The first theorems on the long-cycle route to (U), all valid for every n. No new bound at s(9); (U) and (L) remain open. [Report](research/S034_OPERATION_LONG_CYCLES.md):
- **Rigidity is a theorem (n ≥ 5).** A 2-regular induced subgraph of Q_n with exactly 2^(n−1) vertices is a square half or an octagon half H_n. There are 2C(n,2) + 24C(n,4) of them, in two orbits. The proof has two ingredients:
  - degree duality: an exact half with max degree ≤ k has a complement with max degree ≤ k once n > (k+1)(‖A_S‖² − k);
  - a purely combinatorial partition theorem: two 2-regular classes always form a square or octagon split.
  n = 5, 6 use the complete enumeration. The conjecture is false as stated at n = 4.
- **Quadratic stability.** A set with max degree ≤ 2 and deficit D has all but O(n²(D + p)) vertices on 4-cycles and standard octagons. Hence c(n), s(n) + 1 ≤ 2^(n−1)(1 − 1/(22n²) + O(n^(−3))). Numerically this is weak (for coils it is below Solov'eva 1987).
- **The barrier is exact.** Bad exterior mass ≈ 2nD is an identity, and the pointwise spectral weight is fixed by the exterior degree up to O(1/n).
- **Linear stability** is conjectured with constant 7. That constant is sharp in every dimension, via 480 disjoint pairs of 14-coils in Q5. It would give c(n) ≤ (7/16)2^n and (U) for snakes, and it is reduced to a local spectral-weight conjecture.
- **Prior art:** the Byrnes–Harley–Spinu constraints C1–C7 are transcribed in [PRIOR_ART_ASYMPTOTICS.md](research/PRIOR_ART_ASYMPTOTICS.md).

Code and logs are in [research/verification/s034](research/verification/s034/). The next session is [S035](NEXT.md).
