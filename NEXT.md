# S032 — Operation Pick and Glue (next-session prompt, ready to execute)

**Repository:** https://github.com/jfairfaxball-348/snake-in-a-box

**Start from:** branch `claude/adoring-hypatia-1p8f5p` at the S031 commit (the commit that adds `research/S031_OPERATION_RIGID_HALVES.md`), or `main` if the owner has merged it. The ancestry is S031 → `9401c60` (`main` after the owner-approved merge of S027–S030) → S030 `7194322`.

Do not touch any of the following:
- `main`;
- `formal/`;
- `LICENSE`;
- the frozen S009 <=240 proof, its metadata or the Palomar package.

The upper bound is registered in Palomar (PALOMAR-2026-12-19-000064, from commit `c82539f`). The paper is in `papers/240-upper-bound-proof/`. Develop on this session's own branch and merge into `main` only with the owner's approval. No external contact or submission (arXiv or other) without the owner's approval.

**Read first:**
- `AGENTS.md`, especially the S027, S028 and S030-close owner instructions and the compute rules.
- `README.md` (S029–S031 sections).
- `research/S031_OPERATION_RIGID_HALVES.md`, in full:
  - Theorem 1.3 (single-use classification);
  - Lemma 1.2 (letter-once, computer-assisted);
  - Lemma 2.2 (typed balance identity);
  - Lemma 2.3 (Lemma W) and Theorem 2.4 (Q6 c = 2, human);
  - Propositions 2.5–2.6 (c = 3 residual);
  - §2.7 (why W fails for c = 3, 4);
  - Propositions 3.1–3.2 and §3.3 (Q7 c = 1 ledger, rigidity collapse, approval request);
  - Lemma 4.1, Theorem 4.2, Propositions 4.4–4.7 and Theorem 4.6 (Huang-square criterion and the Q9 statement).
- `research/S030_OPERATION_FOREST_RECURSION.md`: Lemma 2.1, Lemma 2.3, Theorem 2.10, Theorem 3.1 with Lemmas 3.3–3.4, Theorem 4.2, Proposition 5.1, Lemma 6.3 and Corollary 6.4.
- `research/S029_OPERATION_CALIBRATION_LADDER.md`: §2, §4 (type lemmas 4.3–4.5) and §4.4.
- `research/S028_OPERATION_STRATEGY_REVIEW.md`: barriers B1–B4 and d_m.
- `research/S009_OPERATION_JOINT_FACE_CLOSURE.md` and the S009 material on exterior/port profiles. These are needed for Task 5; read only, never edit.
- The S031 sections of `research/THEOREM_REGISTER.md`, `research/OPEN_QUESTIONS.md` and `research/CORRECTIONS.md`.
- `research/verification/s031/`: `run_all.sh`, `s031lib.py`, `lemma_w.py`, `q6_c3_residual.py`, `satengine2.py`, `huang_square.py`.

## State at start

**Bounds.**
- Repository: 191 <= s(9) <= 240 edges.
- Leaps in Bounds (refreshed 19 December 2026): 191–247.
- minortriad, n = 9: snake 191, coil 192.

**Exact values (literature, edge convention):**

| n | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|
| s(n) | 7 | 13 | 26 | 50 | 98 |
| c(n) | 8 | 14 | 26 | 48 | 96 |

**What S031 proved.** Λ_n(k) is in vertices.
- *By hand:*
  - the 14-vertex Q5 snakes with a single-use letter form 4 classes (Theorem 1.3);
  - the typed balance identity (Lemma 2.2);
  - **Lemma W**: W = Q5 \ (N[x] ∪ N[y]) with d(x,y) ∈ {3,5} has no split into two induced 10-vertex LFs with k_F + k_G <= 3. Proofs via the Desargues graph and R(3,3) for d = 5, and three 6-cycles plus two hubs for d = 3.
  - Hence **Q6 c = 2 is fully human**, for snakes and coils (Theorem 2.4). With S029/S030, every Q6 case c <= 2 is human.
- *Computer-assisted (Q5 level, validated):*
  - the letter-once lemma (every 14-vertex Q5 snake has letter counts (1,2,3,3,4));
  - the c = 3 residual: a hand lemma reduces it to 792 labellings, then 24, all gluing to a cycle plus a path;
  - **c = 4 (patterns (4,0), (3,1), (2,2), snake and coil)**: still the S030 certificate, re-run with engine v2.
  - Lemma W alone does not close c = 3 or c = 4: W-splits exist.
- *Q7 c = 1:* the O-incidence ledger has one free parameter. Rigidity collapses: there are 9 free O-slots against 0 at Q6 c = 2. In Q7 a free count of 0 needs c >= 4. An owner-approval request for a Q6 saturation tree was recorded (estimate >= 10^6 leaves, hours to days). It was **not run**, and S031 recommended against it as stated.
- *Q9:*
  - **Huang-square criterion**: if |H| > 2^(n−1), then ρ(D_H + A(Γ_H)) >= n, where Γ_H joins the distance-2 pairs with exactly one common neighbour in H. This is stronger than ρ(A_H) >= √n.
  - Hence a 193-vertex Q9 snake admits no exterior 64-set keeping that radius below 9, and has at most 63 "sparse pendant" exterior vertices (Theorem 4.6). s(9) <= 191 would follow from an exterior-packing lemma.
  - Counting guarantees only 49 exterior vertices of S-degree <= 4.

## Owner rules for this session (unchanged from S028–S031)

- Mathematics, not the solver/enumeration route. Proofs must be human-readable.
- Computation is limited to:
  - verifying a candidate object;
  - exact certificate arithmetic;
  - small exhaustive checks of stated lemmas, in dimensions below the target cube or on bounded local configurations.
- Every computer-assisted lemma must be validated by an independent brute force and labelled as computer-assisted.
- No snake or coil search in the target cube.
- No SAT/ILP, annealing, beam search or open-ended DFS.
- **For a Q7 rung, Q6 is below the target.** Even so, any Q6-level exhaustive computation or saturation tree larger than a few minutes on one core needs owner approval: ask first, with a size estimate. That includes the Q7 c = 1 saturation tree (S031 §3.3) and exact Λ6(k). If the owner has answered S031's request, follow the answer. Absent approval, do not run it.
- Downloads of external data banks need owner approval (AGENTS.md S027). This includes published snake witnesses.
- No external contact or submission without owner approval.

## Objective (principal outcome)

Close the remaining gaps of the Q6 rung by hand, build the first rigidity layer for Q7, and turn the Q9 reformulation (Theorem 4.6) into a concrete exterior statement. Specifically:

1. a **fully human proof of s(6) <= 26 and c(6) <= 26**: hand proofs of the letter-once lemma, the c = 3 glue failure and the c = 4 families;
2. **progress on Q7 c = 1 (d_6 >= 3)** by structure, not computation: a lemma that pins near-extremal Q6 halves enough to remove free O-slots, or a proof that some c >= 4 case at Q7 is W-rigid and closes;
3. at **Q9**, either an exterior-packing lemma for 193-vertex snakes (from S009 profiles) that feeds Theorem 4.6, or a precise proof that S009-type information cannot supply 64 low-load vertices.

## Tasks (pursue several, combine, red-team)

### 1. Letter-once lemma by hand (S031 Lemma 1.2)
- A 14-vertex Q5 snake with all letter counts >= 2 has one of the patterns (2,2,3,3,3), (2,2,2,3,4) or (2,2,2,2,5), so it has a letter with c = 2.
- Project along that letter. In Q4: |O| = 4, the halves have 14 − 2 = 12 vertices in P, and there are two crossings with the S030 crossing cost.
- Write the residual tree in the style of S030 Lemmas 3.3–3.4 and S031 Theorem 1.3. Use the S031 list of the four c = 2 classes (`q5_structure.py` (d)) as the target: every survivor must have a single-use letter elsewhere.
- Deliverable: a hand proof, checked by an exhaustive Q4 brute force. Together with Theorem 1.3, this gives a computer-free 4-orbit classification.

### 2. Q6 c = 3 and c = 4 by hand
- **c = 3** (S031 Propositions 2.5–2.6).
  - Explain why all 24 degree-exact LF pairs glue to a cycle plus a path.
  - Suggested invariants:
    - the inner F-path and G-path as functions of the pick-direction pattern (all 24 have a mixed pattern; the naive rule fails in 96/120 F-sides);
    - the hub vertices (000|00), (111|10), (111|01);
    - a parity count on the 6-cycle structure of W, as in the d = 3 proof of Lemma W.
  - Aim for a page of casework.
- **c = 4** (patterns (4,0), (3,1), (2,2); snake and coil).
  - First test whether Proposition 2.5's degree exactness holds: count odd and even F-vertices as in its proof.
  - Then combine W with:
    - the pick own-half degrees;
    - W–pick edges;
    - the typed balance identity (Lemma 2.2), as a global identity rather than a pruning rule.
  - The S031 W-split counts (§2.7) are the starting point.
  - Target: under 100 named leaves per family, written as tables.
- Validate every step by brute force in Q5 (`lemma_w.py` and `q6_c3_residual.py` are the templates). Record the exact residual if a family resists.

### 3. Q7 rigidity layer
- **(a) c >= 4 at Q7.** S031 Proposition 3.2 says a free O-count of 0 needs c >= 4 and nearly disjoint crossing neighbourhoods.
  - Classify the crossing patterns (type, distance) for which the count is 0 or 1.
  - In those, define W = Q6 \ (N[X] ∪ forced O) and look for a Lemma-W analogue.
  - All of this is bounded Q6-local structure: state any computation and its size first, and keep it to a few minutes.
- **(b) c = 1.** Use Theorem 1.3 and Lemma 2.2 on the halves' own projections:
  - F and G are Q6 snakes with 25–27 vertices sharing the end x;
  - S031 observed that no 27-vertex Q6 snake has a coordinate with c = 1.
  
  Seek a joint coordinate b' in which both F and G have small crossing count. Then apply the Q6 machinery (Theorem 2.4-type rigidity) to F and G at once, with the 13-slot O as the coupling.
- **(c)** If a computer step is unavoidable, restate it with a fresh size estimate and **ask the owner** before running it.

### 4. Huang-square theory (S031 §4)
- Prove or refute a **weighted** packing statement. For a snake S of Q_n and an exterior set A, find a positive weight vector certifying ρ(D + A_Γ) < n, using the row structure of Propositions 4.4–4.5:
  - an S-row is 4 at the base;
  - a pendant costs about +1 at its attachment and its neighbours;
  - closed pairs (squares through a turn) subtract 2.
- Characterise the exterior vertices of S-degree s whose single addition keeps every row <= n − 1, in terms of the local turn structure (turn-completion vertices close pairs).
- Calibrate on in-session objects only:
  - the S031 Q6 26-vertex and Q7 34-vertex objects;
  - improved doublings;
  - parity products (S030 Lemma 2.9).
- Re-check the literature: is Theorem 4.2 known (Huang-type second-neighbourhood bounds; Laplante–Naserasr–Sunny; signed-graph surveys)?

### 5. Q9: couple S009 exterior profiles to Theorem 4.6
- Read S009's exterior/port-profile classification. List, for a 193-vertex (or 241-vertex, in S009's setting) snake, which exterior S-degree and closure configurations S009 proves are admissible, and with what counts.
- Determine whether these profiles force at least 64 exterior vertices of low Huang-square load (row cost <= 8 after addition) that are pairwise compatible. That would give s(9) <= 191.
- Alternatively, prove an exact limitation: for example, exhibit admissible local profiles in which every exterior vertex costs >= 9.
- State exactly what is proved about 192-edge Q9 snakes, with status labels.
- Do not edit S009 files.

### 6. Prior art, listings, red-team
- Kautz 1958 (IRE Trans. EC-7, 179–180), Davies 1965 (IEEE Trans. EC-14, 261), Adelson–Alter–Curtz 1973 (Congr. Numer. 8, 111–124), Östergård–Pettersson 2015 (exhaustive search, Graphs Combin.): read where accessible, and settle the novelty of the S029–S031 hand proofs. Do not claim first discovery.
- Refresh Leaps in Bounds and minortriad.
- Re-derive every hand proof independently. Check that no step uses s(6) = 26, s(7) = 50 or any value it is meant to prove. Record every correction in `research/CORRECTIONS.md`.

## Verification and deliverables

- `research/S032_OPERATION_PICK_AND_GLUE.md`. Contents:
  - an outcome table;
  - theorems with full proofs;
  - Q6 status (fully human or the exact residual);
  - Q7 status;
  - the Q9 statement and barriers;
  - failed routes with their exact barriers;
  - status labels: proved by hand / computer-assisted / evidence / conjecture.
- `research/verification/s032/`: scripts, `run_all.sh` and `logs/SHA256SUMS`. Deterministic, n <= 5 or bounded local Q6 configurations within the owner's limits, plus verification of explicit objects. No search in any target cube.
- Updates to:
  - `research/THEOREM_REGISTER.md`, `research/OPEN_QUESTIONS.md`, `research/LOG.md`, `research/CORRECTIONS.md`, `research/MASTER_FINDINGS.md`;
  - the S032 section of `README.md`;
  - a new self-contained `NEXT.md` (the S033 prompt).
- A commit and push on this session's branch. Report any failure to commit or verify.
- **The final chat response must contain the full next-session prompt, ready to copy.**
