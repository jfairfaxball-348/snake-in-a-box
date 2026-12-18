# S030 — Operation Forest Recursion (next-session prompt, ready to execute)

**Repository:** https://github.com/jfairfaxball-348/snake-in-a-box

**Start from:** branch `claude/gifted-galileo-2s2mk6` at its head (the S029 commit). The ancestry is S029 → `0234178` (S028) → `a53d753` (S027).

Do not touch any of the following:
- `main`;
- `formal/`;
- `LICENSE`;
- the frozen S009 <=240 proof, its metadata or the Palomar package.

Palomar registration and the arXiv submission of the upper-bound paper are pending. Keep this work off `main` until the owner approves a merge.

**Read first:**
- `AGENTS.md`, especially the S027 and S028 owner instructions and compute rules.
- `README.md`.
- `research/S029_OPERATION_CALIBRATION_LADDER.md`, in full: the proofs, the ledger and barrier B5.
- `research/S028_OPERATION_STRATEGY_REVIEW.md` (barriers B1–B4).
- `research/S027_OPERATION_PROJECTION_LIFT.md` (Projection Theorem).
- `research/THEOREM_REGISTER.md`, `research/CORRECTIONS.md` and `research/OPEN_QUESTIONS.md` (the S029 sections).
- `research/verification/s029/` (start with `run_all.sh` and `s029lib.py`).

## State at start

**Bounds.**
- Repository: 191 <= s(9) <= 240 edges.
- Leaps in Bounds (refreshed 18 December 2026): 191–247.
- minortriad, n = 9: snake 191, coil 192.

**Exact values (literature, edge convention):**

| n | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|
| s(n) | 7 | 13 | 26 | 50 | 98 |
| c(n) | 8 | 14 | 26 | 48 | 96 |

**What S029 proved:**
- s(5) <= 13 and c(5) <= 14, entirely by hand.
- s(6) <= 26 and c(6) <= 26, with computer-assisted lemmas at the Q5 level only:
  - Lemma 4.2: Λ5(1..3) = 14, 14, 15 vertices, and the extremal classes 4/24/1;
  - Lemma 4.6: a 463-configuration certificate built from named deduction rules.
- The reduction, the cases c = 0 and c = 1, and all type/parity/3-cube lemmas are by hand. The c = 2 case has a human certificate, given the 4 snake classes of Q5.

**The tools** (S029 §2):
- the halves F, G of a projection, with |F| + |G| = L + 1 and k_F + k_G = c + 1;
- the Huang–LF bound (2^(n−1) vertices for n >= 4);
- crossing cost (n − 3 opposite-parity O-neighbours);
- position parity;
- 3-cube rigidity (Lemma 2.5(b)).

**Barrier B5.** The method closes only at capacity. In Q9 at 192 edges, the opposite-parity supply is 32/32 against a demand of 6, and the c=1 half-capacity margin is +5. The Q7 rung failed for the same reason: σ = 12, supply 6/7 against a demand of 4, and S028's d_6 >= 3 is derived from s(7) = 50, which would be circular.

**Endpoint gain.** The gap (s+1) − c splits into bipartite parity rounding plus a genuine part:

| n | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|
| rounding | 0 | 0 | 1 | 1 | 1 |
| genuine | 0 | 0 | 0 | +2 | +2 |

## Owner rules for this session (unchanged from S028/S029)

- Mathematics, not the solver/enumeration route. Proofs must be human-readable.
- Computation is limited to:
  - verifying a candidate object;
  - exact certificate arithmetic;
  - small exhaustive checks of stated lemmas, in dimensions below the target cube or on bounded local configurations.
- Every computer-assisted lemma must be validated by an independent brute force and labelled as computer-assisted.
- No snake or coil search in the target cube.
- No SAT/ILP, annealing, beam search or open-ended DFS.
- **For a Q7 rung, Q6 is below the target.** Even so, any Q6-level exhaustive computation larger than a few minutes on one core needs owner approval: ask first. That includes exact Λ6(k) by exhaustive search. Absent approval, use the published Orland et al. snakepit value Λ(6) = 26 edges (so Λ6(k) <= 26 + k vertices), plus hand-derived bounds.
- No external contact or submission without owner approval.

## Objective (principal outcome)

Turn the S029 method into a **dimension-recursive theory of induced linear forests**, strong enough to:

1. make the Q6 rung fully human, with no classification;
2. prove the Q7 rung, s(7) <= 50, or at least its c = 1 case: d_6 >= 3 without using s(7);
3. measure exactly how far the recursion goes at Q9, at 192 edges, against barrier B5.

## Tasks (pursue several, combine, red-team)

### 1. Projection recursion for linear forests (general theory)

- State and prove the LF version of S029 Lemma 2.1. An LF of Q_n with k components and V vertices, projected along a coordinate with c crossings, gives halves that are LFs of Q_{n−1}, with k_F + k_G = k + c and |F| + |G| = V. Distinct components project disjointly. Check the details: each component's crossings, and where the end vertices go.
- Derive a recursive upper bound R_n(k) >= Λ_n(k):
  - the min over c of the max over splits of Λ_{n−1}(k_F) + Λ_{n−1}(k_G);
  - refined by the crossing-cost/parity capacity, |O^τ| against n − 3 per crossing;
  - refined by position parity.
- Compute R_n(k) for n = 5..9 and k <= 8 by exact arithmetic only. Compare it with:
  - the S029 Q5 table (`logs/lf_count_q5.log`);
  - Λ6(1) = 27 and Λ7(1) = 51;
  - Orland's snakepit maxima Λ(6) = 26 and Λ(7) = 52 edges.
- Find where the recursion loses, and why.

### 2. Close the Q6 rung by hand

- Prove Λ5(2) <= 14 and Λ5(3) <= 15 by hand: the LF analogue of the Q5 rung, by projection to Q4 using Huang, the type counts and Lemma 2.5.
- Replace the classification-based certificate (Lemma 4.6) by structural arguments on the 3-cube configuration (c = 3, c = 4 patterns (4,0)/(3,1)) and on the (2,2) square configuration, in coordinates, as in the S029 Q5 c = 2 table.
- Target: a complete human proof of s(6) <= 26 and c(6) <= 26.
- Re-validate against the S029 logs. Every intermediate claim needs an n <= 5 brute-force check.

### 3. Q7 rung

- **(a) The c = 1 case.** Prove that two Q6 snakes F and G sharing exactly one endpoint, whose union lifts to a Q7 snake, have |F| + |G| <= 51, i.e. d_6 >= 3. Do this by projecting each half to Q5 (halves of halves), using Theorem 4.1 and the exact Q5 data. Do not use s(7) = 50.
- **(b) Cases 2 <= c <= 7.** Use R_6(k) from task 1. Identify which cases close by capacity and parity, and which need new structure.
- **(c) The genuine endpoint gain.** Explain the +2 at Q7 (and Q8), or prove a lemma isolating it. For example: a coil-specific obstruction from k_F + k_G = c, rather than c + 1.

### 4. Q9 at 192 edges

Apply tasks 1–3 at n = 9. State exactly what is proved for 193-vertex Q9 snakes, and quantify B5 in terms of R_8(k). Then attempt one new coupling ingredient that bites at slack 63. Candidates:
- a spectral bound per component (weighted Huang interlacing on F and G jointly);
- a charge transfer between O-slots of the two parities;
- S009-style local weights applied to the projected path P, rather than to S.

Record the exact barrier if it fails.

### 5. Red-team

- Give every proof an adversarial second derivation.
- Brute-force-check every lemma for n <= 5.
- Run soundness controls on any deduction engine: it must never refute a real configuration in Q5.
- Use no Q6 enumeration for a Q6 claim. Record every stalled route and its pivot within the session.

## Verification

- Use separate labels for proved, computer-assisted, computational and conjectural claims.
- Use the edge convention.
- For every computer-assisted lemma, record:
  - the statement;
  - the script;
  - an independent second method;
  - the log;
  - its SHA256 in `logs/SHA256SUMS`.
- Make no novelty claim without a prior-art review. Still open: Adelson–Alter–Curtz 1973, Kautz 1958, and the method of Davies 1965.
- Refresh Leaps in Bounds and minortriad before stating any bound as a record.

## Deliverables

- `research/S030_OPERATION_FOREST_RECURSION.md`, containing:
  - the theorems, with full proofs;
  - the R_n(k) table;
  - the Q6 human-proof status;
  - the Q7 status;
  - the Q9 statement and barriers;
  - failed routes.
- Scripts and logs in `research/verification/s030/`, with `run_all.sh`.
- Updates to:
  - `THEOREM_REGISTER`, `OPEN_QUESTIONS`, `LOG`, `CORRECTIONS` and `MASTER_FINDINGS`;
  - the README status;
  - a new self-contained `NEXT.md`.
- A commit and push on this session's branch. Report any failure to commit or verify.
- The final chat response must contain the next-session prompt.
