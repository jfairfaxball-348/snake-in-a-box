# Theorem register
Status labels: paper-derived (not independently certified), external-certified, and open. All lengths edges.
- S001: exact transition-word admissibility, fibre visit count, square packing, boundary pair moments (see session).
- S002: degree dispersion (equivalent to external eightF5_identity), local compatibility, component ownership, parity transport, GF(2) inverse.
- S003 L: Q1>=5a1-e1 for Q9 with s>33. Paper-derived.
- S003 D: Q2>=2a2-2e2-F0-2; collision-free unmarked degree-two corner injection. Paper-derived, using geometry overlapping upstream HypercubeF1Cuts.
- S003 D-even: Q2>=2a2-e2-F0-2 for even edge length. Paper-derived; central new parity ownership step.
- S003 global certificates: m<=244 generally, no m=244 by same-parity endpoint certificate, thus s(9)<=243. Paper-derived, priority independent audit. External record remains 247 until certified/accepted.
- S003 coordinate syndrome, r3 excess identity and binary projections: necessary, not sufficient.
See [S003](S003_OPERATION_PARITY_LOCK.md) for full proofs, source provenance and caveats.

- S004 audit: S003 <=243 independently rederived in a new session, no flaw found; not external certification.
- S004 matching: A<=2, F=B-D0+U, C+D0<=3 (zero for same-parity endpoints or endpoint distance >=5); paper-derived geometry.
- S004 local potential: P(x)<=0 by 744 exact low-degree profiles and six algebraic high-degree maxima; sum P=278s-67716+8U-14A-8D0-10C. Exact-checker-backed derivation of s(9)<=242 edges; not Lean-certified or externally accepted. Supersedes S003 research upper bound.
- S004 residual: at s=243 vertices, sum(-P)+8U=162+14A<=190. General odd-dimensional moment/corner inequality, companion geometry and joint fibre capacity are necessary conditions, not sufficiency.

- S005 audit: S004 <=242 arithmetic independently rechecked (744 profiles, six high-degree maxima), geometry red-teamed without flaw found.
- S005 marked B opposite degree >=8, companion capacities L20,L21,L30 and parity0 high-square cut Lh: paper-derived. Parity-specific moment and edge-balance identities for 243 vertices.
- S005 <=241 edges: exact integer local dual checked in two implementations, 122714 profiles, margin 384611. Paper/computational proof pending independent geometry and formal review; not externally certified. See S005 report and verifier.
- S005 opposite-parity frontier at 242 vertices: necessary residual <=498, parity-specific moments and D=3 versus D>=5 split. No exclusion of 241 edges.

- S005 close-out refinement: marked B opposite degree >=8 together with unmarked B opposite degree >=7 implies global D0=0. An adjacent second B would have a low opposite, and an opposite B would have degree >=7. Thus all B squares have unique ownership even at D=3; C alone remains in the opposite-parity matching correction. This supersedes earlier suggestions that duplicate B ownership might occur; S004 inequality remains valid. Residual upper limit 498 unchanged.

- S006: S005 <=241 independently red-teamed, arithmetic 122714 scores and margin 384611 reproduced; compressed DP 3369 final checks; no flaw found, no kernel or external certification.
- S006: unique ownership and marked degree-three companion t<=2 confirmed; A-to-marked-site degree injection; C<=2 (D=3) and even |H|>=14; residual <=488 (<=468 at D>=5), parity-specific residual identities. Two exact symmetric integer aggregate models survive; no <=240 theorem.

- S007: S006 arithmetic reproduced (122714, 3369 compressed, margin 384611), no S005 flaw found, no Lean kernel. C=0 for opposite-parity long paths, so residual <=468 for all D. Zero-square r3 3-face transport: opposite r in 4..6 except one r3 exception per endpoint; exact isolated-row capacity and square-edge handshake. Both S006 models excluded. New exact interval model F=B=48, A=2, R=468 passes closure but fails port saturation 8>6. No <=240 theorem. Two-coordinate dense fibre identity paper-derived. See [S007](S007_OPERATION_SQUARE_HANDSHAKE.md).

- S008: high-high port incidence lower charge max(max l_j, ceil(sum l_j/2)) <= unowned square incidence, summed per parity <=Hhi_p-B_p. Excludes all S006 and S007 interval witnesses. Exact companion-pair capacity on local square graph, count-port+closure witness excluded 16>15; typed-square-only witness excluded by closure 87>2. Dense-empty square fibre capacity inequality. Paper-derived necessary conditions, exact witness checks; no <=240 theorem or Lean/external certification.

- S009: shared-opposite unmarked B owner edges disjoint from all other B edges, marked degree-two ports unique; four owner packing cuts. Four-direction overlap: at most two pure-source triples in any four-set of isolated rows, closure cap 5,2,1 for 5,4,3 available rows. Paper-derived geometry, see S009 report.
- S009: **s(9)<=240 edges** exact-checker-backed paper proof, 31454 admissible profiles through degree9, two independently executed integer verifiers, margin 5500 (5940>440). No symmetry, no global solver. Candidate frozen for formal verification and publication; no kernel or external acceptance. S005 <=241 is fallback, not a dependency.

- S010: S009 exact arithmetic independently reproduced (31454, margin 5500); geometry reviewed without flaw found. Same-parity moments and closure exception <=2 entirely parity0; doubly marked q0 degree2 owner must own square with high opposite >=7. Endpoint leaf incidence <=4, pure n1<=1, unmarked B companion extra-port transport, singly marked opposite exactly8 and degree-specific marked-extra matching; paper-derived necessary cuts. Exact rational 57-profile D>=4 local witness survives. No <=239 theorem, kernel or external acceptance.

- S011: double-cheap unmarked B33 owner forces c+i+j in T with degree 2..7; both degree2 t0 extras exclusive to high-square K22H,t1 roles. L1–L3 parity cuts from double-charge, low-low exception and degree-two capacities; paper-derived necessary conditions. S010 witness excluded exactly. New exact fractional witnesses both D>=4 and D2 (46/47 profiles), no <=239 theorem. Conditional leaf-linked r3,t1 closure: T target r>=5-h with two isolated S directions, S target injects into internal q middles at leaf. Not used in LP. S009 unchanged; no kernel/external acceptance.

- S012: low-port leaf source injection, K137 unowned high-square/partner/shared-square/port inequalities, S-branch q-middle charge, joint pure/leaf-linked closure, exact local incidence target capacities and leaf-labelled weighted capacity. Paper-derived necessary constraints; both S011 witnesses excluded, new exact D>=4/D2 witnesses (46/40 profiles) survive. Discovery matrix high-high charge error invalidated attempted duals; corrected before closing. No <=239 theorem. S009 <=240 frozen, S005 <=241 fallback, no Lean kernel/external acceptance. See S012 report.

- S014: Lean verified multisets_complete, batchStep, gap_mem_checks, gap_of_root_batch, edge_antisymmetric, globalContradiction, degree 1/2 roots and degree 9 tail at 61d1d06, run 49605792556 arithmetic success. Interior-neighbour lemma allowed axioms; prefix build failed type inference, corrected but not yet validated. Full arithmetic/geometry/headline and Comparator open. See S014 report.


## S015 checkpoint (15 December 2026)
S014 runs 49606860293 and 49606860391 succeeded at e8843204be3409642b376b8562966514b4faca91. The combination job kernel-checked rootBatch and universal_gap with permitted standard axioms; prefix and pooled first four moments passed Lake. S015 stages committed degree sources and Lake targets, fifth moment and conditional global sum bridges, pending fresh CI. Graph-to-profile geometry and complete headline remain open. See [S015](S015_OPERATION_GEOMETRY_BRIDGE.md) and NEXT.md. No new bound or external acceptance.


## S016 checkpoint (15 December 2026)
S015 run 49612575813 arithmetic succeeded (three exact checkers and generator byte equality); geometry failed in Moment/Sum after successful prefix and shell. S016 implementation d28dab0fd585ae22859df302a0cb72afc34cbf88 repairs those modules and stages endpoint parity, mark <=1 and non-isolated complement lemmas. S016 run 49613904081 completed success for both jobs at d28dab0fd585ae22859df302a0cb72afc34cbf88. Geometry 152790409618: prefix, Shell, Moment and Sum built successfully; endpoint_parity, endpoint_mark_le_one, complement_degree_pos, emptyPairs_partition_count, squareCount_eq_unordered, two_mul_squareCount, sum_squareCount, falling_shell, pooled_M, sum_edge_cancel and sum_dual all reported only propext, Classical.choice, Quot.sound. Arithmetic 152790410335 passed all checker, pilot, and generated-source comparison steps. These are verified components, not a proof of the unconditional headline. Index-based q cap and directional incidence proof route documented in [S016](S016_OPERATION_LOCAL_GEOMETRY.md). Full geometry and unconditional headline remain open; no external acceptance.


## S017 checkpoint (15 December 2026)
S016 exact-SHA success reconfirmed. S017 implementation 543fa72c15ba0880f2d4b73060f7736f125c43aa stages pooled_all_moments, actual sorted complement-neighbour profiles, mapped sums, actual edge cancellation and square-port symmetry. Focused CI run 49615424176 geometry 152795927100 pending at closeout, arithmetic 152795929902 skipped intentionally; new declarations are not yet kernel-certified. [S017 report](S017_OPERATION_PROFILE_REALIZATION.md) records a shorter adjacent-leaf exclusion by a closed S subset of at most 72 vertices (paper-level), remaining geometry and exact verification gaps. No headline, Comparator or external acceptance. S009 and S005 unchanged.

S017 run 49615424176 geometry 152795927100 completed SUCCESS at 543fa72c15ba0880f2d4b73060f7736f125c43aa; logs pin SHA and show Lake build success (2766 jobs, 18:31:07Z). pooled_all_moments, profile_perm, profile_length, profile_mem, profile_multiplicity, profile_sorted, profile_map_sum, actual_edge_cancel, squarePorts_flip all report only propext, Classical.choice, Quot.sound. Arithmetic 152795929902 intentionally skipped. No rerun needed for unchanged code. Actual profile multiplicity-to-filtered-finset count and ks specialization, remaining geometric inequalities, headline, full Lake build and Comparator remain open.


## S018 checkpoint (15 December 2026)
S017 exact-SHA geometry success reconfirmed. S018 corrected implementation 500496797c81a01e97c5475937271f221854b1c5 adds actual multiplicity/cardinality, degree-sum and directional overlap/square incidence proofs in Snake240Profile.lean. Geometry run 49617991263 job 152805248552 in progress at inspection, arithmetic 152805251082 skipped; initial run 49617876141 cancelled. No new declarations certified until exact-SHA log check. [S018 report](S018_OPERATION_DIRECTIONAL_INCIDENCE.md) gives next balance and subset incidence route. q range, adjacent leaves, balance, nonleaf and interval cuts, structural owner/transport geometry, actual localOK, headline, full Lake build and Comparator remain open. S009/S005 unchanged, no external acceptance.

S018 run 49617991263 geometry 152805248552 completed SUCCESS at 500496797c81a01e97c5475937271f221854b1c5. Logs pin SHA and show Lake build success (2766 jobs, 18:43:39Z). count_indicator reports propext and Quot.sound; profile_count_card, profile_ks, profile_count_directional, squarePorts_inter, squarePorts_overlap and squarePorts_sum report only propext, Classical.choice, Quot.sound. exteriorDirs_card compiled in the same module. Arithmetic 152805251082 intentionally skipped. Initial run cancelled; no rerun of full arithmetic matrix. These seven audited declarations are now verified, not merely staged; local balance, q cap, adjacent-leaf exclusion, nonleaf and interval inequalities, structural geometry, headline and Comparator remain open.


## S019 checkpoint (15 December 2026)
S019 implementation 269391de3fa1305554d52282385db9748cfc8422 stages nine audited actual directional-incidence declarations including actual_directional_balance and squarePort_nonleaf in Snake240Profile.lean. Initial 250ce379b99440907055d70c173d50caeee5730d run 49621918144 geometry 152819235600 cancelled; arithmetic 152819235954 succeeded. Latest run 49622040715 geometry 152819864355 and arithmetic 152819863008 in progress at inspection. No new Lean declaration certified yet. The geometry-only message token did not match the existing S017 profile gate, so the small arithmetic smoke job was inadvertently repeated; no full degree matrix rerun requested. No headline or Comparator. S009 and S005 unchanged. See [S019 report](S019_OPERATION_INCIDENCE_CLOSURE.md).

## S020 endgame checkpoint (15 December 2026)
[S020 report](S020_OPERATION_ENDGAME.md): bulk implementation c8d0f715596db4e35c47ef399d843e63dbc6520f stages ordinary profile admissibility, active-direction q cap, degree-two owner geometry and A endpoint injection, marked C exclusion, generic interval cuts, pure-source laterals and triple-family cap, plus a conditional final interface naming all six remaining structural sums. Run 49627084754 geometry 152837735358 FAILED at profile step (prefix, shell, moments, sum succeeded), arithmetic skipped. Individual permitted-axiom reports are not a complete successful module build; last fully successful profile checkpoint remains S018. Latest fixes await CI. Remaining G1–G5 shared-opposite packing and pure closure transport/exception counting, successful compilation, unconditional headline, full Lake and Comparator. No change to S009/S005 or arithmetic matrix; no external submission, no licence decision. See NEXT.md.


## S021 structural-lock checkpoint (15 December 2026)
Code pin `8b9284939a134661f4576cfb87a03d30561610c1`. S020 conditional contradiction, local admissibility, and interval interface now report permitted axioms in exact run 49631064913, geometry 152851972320, despite overall failure. Individual S021 companion, shared-base, pure target, isolated capacity, finite transport and diagonal-hit lemmas report permitted axioms. G1–G4 joint owner packing and global transport, G5 explicit indicator repair, and back-port isolation are staged; full global cuts not yet certified. Remaining closure: column forest and endpoint injection, four-set transport and exact sum; then unconditional Solution, full Lake and official Comparator. See [S021 report](S021_OPERATION_STRUCTURAL_LOCK.md) for precise logs. S009 and S005 unchanged.


## S022 — Final Assembly (2026-12-15)
At code checkpoint `22b03643d6218e81a1738652b58ad05c55b40eb7`, all six structural sums and independent unconditional Solution have source-level proof candidates. S021 owner-cut errors repaired in source; closure uses isolated triples, four-set overlap, double-column index capacity, degree-three endpoint injection, and exact transport. Full kernel/axiom/Comparator verification pending; no certified headline claim. S009, S005 and S014 arithmetic preserved. See [S022 report](S022_OPERATION_FINAL_ASSEMBLY.md).


## S023 — Kernel Acceptance (15 December 2026)
Bulk compiler repairs at `67bffcad2923ad9b3b376d95b32ee3e63655143c`. Prior geometry run 49644797261 failed; full run 49644883549 cancelled before axiom audit and Comparator. New bounded run 49646707957 arithmetic passed; geometry and full run 49646707761 pending at report. All six sums remain source candidates until successful module and independent Solution build. No certified headline or external acceptance. S009, S005 and S014 unchanged. See S023_OPERATION_KERNEL_ACCEPTANCE.md and NEXT.md.


## S024 — Acceptance Gate (15 December 2026)
Recovered S023 exact CI: arithmetic succeeded; geometry 49646707957 and full certification 49646707761 failed at the same three Profile sites (3548, 3844, 4400); independent headline audit and Comparator skipped. Owner packing and G1–G5 report permitted axioms, but module certification failed; downstream closure recovery sorryAx is not permitted. S024 source commit `4456495bf6092115304f8c36b7d942a6a57548c3` patches all three direct errors without altering mathematical bounds or assumptions. Exact new bounded run 49649149558 and full certification run 49649149566 in progress at inspection. Unconditional 240-edge theorem is NOT yet kernel-certified. Preserve S009, S005 and verified S014 arithmetic. See [S024 report](https://github.com/jfairfaxball-348/snake-in-a-box/blob/main/research/S024_OPERATION_ACCEPTANCE_GATE.md) and NEXT.md.


## S025 — Final Kernel Gate (15 December 2026)
Bounded run [49649149558](https://github.com/jfairfaxball-348/snake-in-a-box/actions/runs/49649149558) completed successfully at proof-source `4456495bf6092115304f8c36b7d942a6a57548c3`: all six structural sums compile, and the five bridge/assembly declarations audited in the geometry log report only propext, Classical.choice, Quot.sound. Arithmetic reproduced 31,454 profiles and margin 5,500. Full certification run [49649149566](https://github.com/jfairfaxball-348/snake-in-a-box/actions/runs/49649149566) remains active at inspection; headline build, independent axiom audit and Comparator acceptance not yet established. No proof-source changes, no new bound, no publication or licence decision. See [S025 report](https://github.com/jfairfaxball-348/snake-in-a-box/blob/main/research/S025_OPERATION_FINAL_KERNEL_GATE.md) and NEXT.md.


## S025 final acceptance (15 December 2026, 21:53 UTC)
**Unconditional theorem internally certified:** `Snake240.snake_9_upper`, every induced path in Q9 has at most 240 edges (241 vertices). Accepted immutable proof-source SHA: `4456495bf6092115304f8c36b7d942a6a57548c3`. [Full certification run 49649149566](https://github.com/jfairfaxball-348/snake-in-a-box/actions/runs/49649149566), job 152916808343, completed SUCCESS. Complete 139,833-character log (1554 lines) retrieved; exact checkout SHA, Lean 4.36.0 and Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842 confirmed. Full Lake build: 2801 jobs, success at 21:27:19 UTC. Independent headline audit at 21:27:27: exactly propext, Classical.choice, Quot.sound, no other axiom. Comparator: con-ron accepted 14868 declarations (--verified) at 21:37:29; NanoDa accepted at 21:42:26; Lean default kernel accepted at 21:53:02; final message “Your solution is okay!”. [Certification log artifact 16932384882](https://github.com/jfairfaxball-348/snake-in-a-box/actions/runs/49649149566/artifacts/16932384882), SHA256 13842315b6158ce92d61695ea8da5567e97425a48fed5a8ffdbbdcdc6af89767. Bounded run 49649149558 also passed at same SHA. No further mathematical repairs required. This is successful internal multi-kernel certification, not external registry or human acceptance. Repository remains private; release, licence, submission and updated novelty claims require owner review. S009/S005/S014 preserved.

## S027 — Projection Lift (17 December 2026; lower-bound workstream)
- S027 T1 Projection Theorem: Q_n snakes with c_a=c correspond exactly to simple paths P in Q_(n-1) with a non-consecutive set D of c positions such that every chord avoids D and separates an odd number of D positions; length N+|D|-1. Proved (paper), machine-checked on the record along all 9 coordinates. Novelty not claimed.
- S027 C2 linked halves: c_a=1 means two Q_(n-1) snakes sharing an endpoint, otherwise vertex-disjoint (adjacency free); hence L<=2s(n-1)+1 (<=197 in Q9) when some c_a=1. Proved.
- S027 L3 endpoint parity: endpoint-preserving surgery changes length by an even amount. Proved (elementary).
- S027 L4/L5 snake doubling and coil doubling (L5 is Wynn-type, known). Proved.
- S027 exact computations (exhaustive, completed): D(3..6)=5,13,25,45; C(3..6)=8,14,26,48 (coil doubling lossless for Q4-Q7); reversal-symmetric even R(4..7)=6,12,26,48; odd 7,11,23,47; c=1 pairs P1(3..5)-1=7,13,25 vs s=7,13,26. Independent Python brute force agrees for base n<=5.
- S027 local-optimality certificates (exact, completed): record 191 (interior windows <=50, two-end retraction <=40), 192-coil (cut <=48 then two-end regrowth gives <=191; rigid for equal-length windows <=32), all 100 Beam-Anchor 190s (interior <=44, ends <=24). Computational, validated against brute force; not a statement about other classes.

## S028 — Strategy Review (18 December 2026; exact-value workstream)
- S028 B1 capacity barrier: (s(m)+1)/2^m > 193/512 for all m<=8; per-subcube capacity bounds are >=198 vertices in Q9, and also fail to exclude the next length in Q5-Q8 (16>=15, 28>=28, 54>=52, 102>=100). Proved (arithmetic on exact values).
- S028 B2 cycle-union barrier: Q4 splits into two induced 8-cycles (12 of 84 8-coils through 0); the parity lift gives an induced 2-regular subgraph of Q_n with 2^(n-1) vertices (pairwise non-adjacent 8-coils, none in a Q3). In Q9 all complement vertices have the S009-admissible profile (2,0,1,0), the A type; S009 excludes it only via A<=2 (S004 8-cycle lemma). Proved; checked n=5..9.
- S028 B3 coil barrier: s(9)=191 forces c(9)=192; snake-coil vertex gap (s+1)-c is -1,-1,0,0,+1,+3,+3 for n=2..8. Proved (elementary).
- S028 B4 single-crossing loss: d_m=2(s(m)+1)-max(|F|+|G|) has d_3..d_5=2 (S027 exact), d_6>=3, d_7>=3; a c_a=1 192-snake needs d_8<=5 (best known 7). Reformulation of S027 C2.

## S029 — Calibration Ladder (18 December 2026; exact-value workstream)
- S029 L2.2 Huang–LF bound: every induced linear forest of Q_n (n>=4) has <=2^(n-1) vertices. Proved (Huang's matrix + interlacing); prior art (Orland et al. App. D, L(n,k)+k<=2^(n-1)).
- S029 L2.3–2.5 crossing cost, position parity, common neighbours / 3-cube rigidity (three same-parity vertices each with 3 neighbours in a 4-set U force U = parity class of a 3-subcube). Proved; Lemma 2.5 checked exhaustively n=4,5,6.
- S029 T3.1 s(5)<=13 and T3.2 c(5)<=14. Proved by hand (Huang in Q4 + counting identity (★) + 10-row table); brute-force re-confirmed.
- S029 T4.1 s(6)<=26 and c(6)<=26. Proved, computer-assisted at Q5 level: c=0,1 and the reduction by hand; Lemma 4.2 (Λ5(1..3)=14,14,15; extremal classes 4/24/1; two independent methods + Burnside) and Lemma 4.6 (463-configuration deduction-rule certificate, 569 leaves, all contradictions). No Q6 enumeration. c=2 also has a human certificate given the 4 classes. Red-team: two independent exhaustive Q5-pair checks find 0.
- S029 P6.2 Q9 analogue at 192 edges: necessary conditions only (halves in Q8 with |F|+|G|=193, |O^τ|>=31 vs demand 6); no contradiction at any c. Barrier B5 (slack ratio).
- S029 observation: the Q6 snake-coil gain +1 is bipartite parity rounding; genuine endpoint gain is 0,0,0,+2,+2 for n=4..8.
