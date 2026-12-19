# S033 — Operation Ladder (next-session prompt, ready to execute)

**Repository:** https://github.com/jfairfaxball-348/snake-in-a-box

**Start from:** branch `claude/happy-hamilton-h8w4gd` at the S032 commit (the commit that adds `research/S032_OPERATION_PICK_AND_GLUE.md`), or `main` if the owner has merged it. Ancestry: S032 → S031 `99e1a24` → `9401c60` (`main` after the owner-approved merge of S027–S030).

Do not touch any of the following:
- `main`;
- `formal/`;
- `LICENSE`;
- the frozen S009 <=240 proof, its metadata or the Palomar package.

The upper bound is registered in Palomar (PALOMAR-2026-12-19-000064, from commit `c82539f`). The paper is in `papers/240-upper-bound-proof/`. Develop on this session's own branch and merge into `main` only with the owner's approval. No external contact or submission (arXiv or other) without the owner's approval.

**Read first:**
- `AGENTS.md`, especially the S027, S028 and S030-close owner instructions and the compute rules.
- `README.md` (S029–S032 sections).
- `research/S032_OPERATION_PICK_AND_GLUE.md`, in full:
  - Theorem 1.1 and Corollary 1.6 (letter-once lemma and computer-free Q5 classification);
  - Proposition 2.1 (c = 3 families and the partner rule) and Observation 2.2 (c = 4 letter counts);
  - Proposition 3.1 (Q7 free-O = 0 classification);
  - §4 (Lemma 4.1, Corollary 4.2, Proposition 4.3, Theorem 4.5, Corollary 4.6, Propositions 4.8–4.9, §4.10).
- `research/S031_OPERATION_RIGID_HALVES.md`: Theorem 1.3, Lemmas 2.2–2.3, Theorem 2.4, Propositions 2.5–2.6, §2.7, Propositions 3.1–3.2 and §3.3, and §4 (Lemma 4.1, Theorem 4.2, Theorem 4.6).
- `research/S030_OPERATION_FOREST_RECURSION.md`: Lemmas 2.1 and 2.3, Theorem 2.10, Theorem 3.1, Lemma 6.3.
- `research/S009_OPERATION_JOINT_FACE_CLOSURE.md` (read only, never edit): the profile definitions (r, e, q, t, K, M), the square-occupancy identities, the per-profile inequality with the antisymmetric edge term w(r, k), and port consistency.
- The S032 sections of `research/THEOREM_REGISTER.md`, `research/OPEN_QUESTIONS.md` and `research/CORRECTIONS.md`.
- `research/verification/s032/`: `run_all.sh`, `s032lib.py`, `letter_once.py`, `c3_structure.py`, `q7_free0.py`, `huang_load.py`. Also `research/verification/s031/`: `q6_c3_residual.py`, `lemma_w.py`, `satengine2.py`.

## State at start

**Bounds.**
- Repository: 191 <= s(9) <= 240 edges.
- Leaps in Bounds (last refreshed 19 December 2026): 191–247.
- minortriad, n = 9: snake 191, coil 192.

**Exact values (literature, edge convention):**

| n | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|
| s(n) | 7 | 13 | 26 | 50 | 98 |
| c(n) | 8 | 14 | 26 | 48 | 96 |

**What S032 proved.** Λ_n(k) is in vertices.
- *Q5, by hand:* every 14-vertex snake has a letter used once (Theorem 1.1). Hence the classification of the 14-vertex Q5 snakes into the four S031 classes is computer-free (Corollary 1.6).
- *Q6:*
  - human for c <= 2 and for every Q5 input;
  - **c = 3:** S031's hand lemma plus 24 labellings. S032 found the invariant: in every surviving pair, both halves' inner paths join the same two crossings (the **partner rule**, computer-checked). F-sides come in family I (3 + 11; 24 sides) and family II (7 + 7; 96 sides).
  - **c = 4:** still computer-assisted. If every letter count is >= 4, the counts are (4,4,4,4,4,7), (4,4,4,4,5,6) or (4,4,4,5,5,5) for snakes, and (4,4,4,4,4,8) or (4,4,4,4,6,6) for coils. So at least three letters have c = 4.
- *Q7 (51-edge snakes):* a free O-count of 0 is impossible for c = 2, 3. For c = 4 it forces two crossings of each type. With interior crossings there are exactly 6 placements up to Aut(Q6), each with W = Q6 \ N[X] of 36 vertices inside P. Q7 c = 1 is not proved.
- *Q9 (Huang-square criterion, M_H = D_H + A(Γ_H), ρ(M_H) >= 9 when |H| > 256):*
  - row-sum identity 1ᵀM1 = Σ deg² − 8□;
  - Rayleigh budget: a certifying 64-set needs an average cost σ² + 5σ − 2e − 8q below 24.17;
  - singleton loads: row(a) = 3σ − e − 2q, row(u) = 4 + σ − 2q_u;
  - weights (1 on S, 2 on A) certify isolated additions of S-degree <= 4;
  - **packing barrier:** 64 isolated additions must be pendant at spacing 3, so isolated additions cannot prove s(9) <= 191;
  - **S009 moment blindness:** the pooled S009 identities at s = 193 hold for a population with no exterior vertex of S-degree <= 2 ((n3, n4, n5) = (1, 240, 78), F = 212);
  - **clean ladders:** for a segment of S and a letter e unused on its incident edges, the translates s_k + e, each with S-degree 1, keep every row <= 5 at any length. A 193-vertex snake therefore has no clean-ladder family with >= 64 rungs. Ladders are not packing-limited (rung spacing 1).

## Owner rules for this session (unchanged from S028–S032)

- Mathematics, not the solver/enumeration route. Proofs must be human-readable.
- Computation is limited to:
  - verifying a candidate object;
  - exact certificate arithmetic;
  - small exhaustive checks of stated lemmas, in dimensions below the target cube or on bounded local configurations.
- Every computer-assisted lemma must be validated by an independent brute force and labelled as computer-assisted.
- No snake or coil search in the target cube.
- No SAT/ILP, annealing, beam search or open-ended DFS.
- **For a Q7 rung, Q6 is below the target.** Even so, any Q6-level exhaustive computation or saturation tree larger than a few minutes on one core needs owner approval: ask first, with a size estimate. Absent approval, do not run it.
- Downloads of external data banks need owner approval (AGENTS.md S027). This includes the published 191-edge Q9 snakes. S032 requested approval for one calibration (below). If the owner has answered, follow the answer. Otherwise do not download.
- No external contact or submission without owner approval.

## Objective (principal outcome)

Finish the human Q6 rung, make the first Q7 W-rigid case close by structure, and turn the ladder route into a theorem about 193-vertex Q9 snakes, or into an exact limitation. Specifically:

1. a **fully human s(6) <= 26 and c(6) <= 26**: a hand proof of the c = 3 partner rule, and hand proofs (or a short human certificate of named leaves) for the c = 4 families;
2. at **Q7**, a Lemma-W analogue that excludes the six c = 4 interior free-O = 0 placements (and the end-crossing variants), by structure;
3. at **Q9**, a **near-clean ladder lemma**: weighted certificates for ladders whose rungs have S-degree 2–4, and a proof that every 193-vertex snake contains enough certifiable rungs (64 suffice). Failing that, a precise limitation, for example an S009-admissible local configuration in which every rung costs >= 9.

## Tasks (pursue several, combine, red-team)

### 1. Q6 c = 3: the partner rule by hand
- Setting: S031 Proposition 2.5 (K = 3-cube on coordinates 1–3, X = {110, 101, 011}|00, O^odd = K^odd, picks x|10 and x|01, odd half-vertices of own-half degree exactly 2) and S032 Proposition 2.1.
- Prove: (a) a family-I F-side (end component s–pick–end, 11-vertex inner path joining the non-singletons) has no compatible G-side; (b) in a II/II pair, both inner paths join s to the same partner.
- Suggested tools:
  - the pick-direction pattern (which pick lies in which half);
  - the hubs (000|00), (111|10), (111|01);
  - the S032 case-B style bichromatic count on the 6-cycles of W;
  - S031 Lemma 2.2 (typed balance) as a global identity.
- Validate with `c3_structure.py`. Target: about a page.

### 2. Q6 c = 4 by hand
- Use Observation 2.2: at least three letters have c = 4. Derive a relation between the crossing patterns ((4,0), (3,1), (2,2)) of two different c = 4 letters of the same snake, for instance through the letter-once structure of the Q5 halves (Corollary 1.6 gives the exact shapes of 14-vertex halves).
- Check S031 Proposition 2.5-style degree exactness in each family. Combine W, pick own-half degrees and the glue.
- Target: under 100 named leaves per family, in tables, each validated by brute force in Q5. Record the exact residual if a family resists.

### 3. Q7 c = 4: Lemma W at 36 vertices
- For each of the six placements of S032 Proposition 3.1 (logged in `q7_free0.log`), describe W (36 vertices, inside P) structurally: degrees, layers, symmetries, as S031 did for d = 3, 5.
- Derive the sizes and component counts of F_W and G_W from the snake. P has 48 vertices; crossings sit on P in some order, and the halves have k_F + k_G = 1 + 4.
- Prove a Lemma-W analogue: no split with those parameters and the pick constraints. Then do the end-crossing variants (overlap 1–2).
- Computation: brute force over 2^36 is not allowed. A bounded propagation check per placement is allowed only if you first state its size and it runs in a few minutes; otherwise ask the owner.

### 4. Q9: near-clean ladders
- Let t_k = s_k + e be the rungs over a segment avoiding letter e. A rung may have extra S-neighbours z = s_k + e + f. For each local configuration of extra neighbours (where z is on S relative to the segment), compute exact rows of D + A_Γ and find weights certifying ρ < 9, as in S032 Theorem 4.5 and Proposition 4.8. Classify which rungs are certifiable: say, cost <= 8 under weights 1 on S and w on rungs.
- **Existence.** Count, in a 193-vertex snake, the pairs (segment, letter) with the segment avoiding the letter. The word has 192 letters over 9 symbols, so long segments avoiding some letter exist. Bound the number of extra S-neighbours of rungs by S009-type exterior counting (Σσ = 1353, Σq = 191, Σ C(σ,2) = 1799 + 2F). Aim at >= 64 certifiable rungs in compatible ladders.
- **Limitation route.** If the extra neighbours are forced (for example, every rung of every long ladder has σ >= 3 with bad q), exhibit the obstruction exactly and check it against the S009 per-profile inequality (w(r, k) edge term and port consistency), which S032 did not evaluate.
- Validate every row formula exhaustively on Q5 snakes placed in Q6/Q7, as `huang_load.py` (f) does.

### 5. S009 profile filters on low-load populations
- Evaluate the S009 per-profile inequality and port consistency on the S032 Proposition 4.9 population, and on the populations that Task 4 needs (the arithmetic is exact and small).
- Decide whether S009 forces any exterior vertex of S-degree <= 2, or any certifiable rung.
- State exactly what is proved about 192-edge Q9 snakes, with status labels.
- Do not edit S009 files.

### 6. Calibration (owner approval needed for downloads)
- "Huang saturation": on the published 191-edge Q9 snakes, the maximum certified augmentation is <= 64. Measure how close ladder certificates come, as a test of whether the route can be tight.
- **Only with owner approval** (S032 asked). Otherwise calibrate on in-session objects only: S031's Q6/Q7 objects, Q5 snakes in Q6/Q7, and the parity products of S030 Lemma 2.9.

### 7. Prior art, listings, red-team
- Read arXiv 2610.36461 ("Linear Programming Upper Bounds for the Coil-in-the-Box Problem") and check overlap with the Huang-square calculus.
- Search for hand proofs of s(6) = 26 and for Huang-type second-neighbourhood bounds. Read Davies 1965 and Östergård–Pettersson 2015 where accessible.
- Refresh Leaps in Bounds and minortriad.
- Re-derive S032 Theorem 1.1 and Lemma 1.3 independently.
- Record every correction in `research/CORRECTIONS.md`. Do not claim first discovery.

## Verification and deliverables

- `research/S033_OPERATION_LADDER.md`. Contents:
  - an outcome table;
  - theorems with full proofs;
  - Q6 status (fully human, or the exact residual);
  - Q7 status;
  - the Q9 statement and barriers;
  - failed routes with their exact barriers;
  - status labels: proved by hand / computer-assisted / evidence / conjecture.
- `research/verification/s033/`: scripts, `run_all.sh` and `logs/SHA256SUMS`. Deterministic; n <= 5, or bounded local Q6/Q7 configurations within the owner's limits, plus verification of explicit objects. No search in any target cube.
- Updates to:
  - `research/THEOREM_REGISTER.md`, `research/OPEN_QUESTIONS.md`, `research/LOG.md`, `research/CORRECTIONS.md`, `research/MASTER_FINDINGS.md`;
  - the S033 section of `README.md`;
  - a new self-contained `NEXT.md` (the S034 prompt).
- A commit and push on this session's branch. Report any failure to commit or verify.
- **The final chat response must contain the full next-session prompt, ready to copy.**
