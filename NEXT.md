# S035 — Operation Local Weight (next-session prompt, ready to execute)

**Repository:** https://github.com/jfairfaxball-348/snake-in-a-box

**Start from:** the latest commit on branch `claude/modest-cray-ltsoex`, the S034 close (commit message begins "S034 Operation Long Cycles"). It contains this `NEXT.md`, `research/S034_OPERATION_LONG_CYCLES.md` and `research/verification/s034/`. Use `main` instead if the owner has merged it.

Ancestry, newest first:
- the S034 close;
- the S034 checkpoints `b42b3a9`, `37ef592` and `1f10772`;
- `d5cb3d8`, the merge of the S033 close `607827d` (branch `claude/intelligent-feynman-1m1n9c`, containing S031–S033) into `main` `a0f9b14`.

Do not touch any of the following:
- `main`;
- `formal/`;
- `LICENSE`;
- the frozen S009 <=240 proof, its metadata or the Palomar package.

The upper bound is registered in Palomar (PALOMAR-2026-12-19-000064, from commit `c82539f`). The paper is in `papers/240-upper-bound-proof/`. Develop on this session's own branch and merge into `main` only with the owner's approval. No external contact or submission (arXiv or other) without the owner's approval.

## Read first

- `AGENTS.md`, in full. In particular the S032-close instruction (a general theory for every n is the principal goal) and the S028 compute rules.
- `README.md`, the S033 and S034 sections.
- `research/S034_OPERATION_LONG_CYCLES.md`, in full. The results this session builds on:
  - Lemma 1.1 (the local identity γ = (own − k)(n − own) + e_k + 2q, every S);
  - Theorem 1.3 (degree duality) and Corollary 1.4;
  - Lemmas 2.1–2.8, Proposition 2.9, Theorem 2.10 (partition theorem) and Theorem 2.11 (classification of 2-regular exact halves; n = 5, 6 computer-assisted);
  - Lemma 4.1 (two-sided weight inequality δ/(n(n−4)) ≤ w ≤ (δ+4)/(n−2)², Σw = 2D);
  - Lemma 4.2 (edge identity Σ_T(r−2) = 2(n−2)D − 2p and the bad-vertex counts);
  - Lemma 4.3 (conditional local rules) and Theorem 4.4 (window lemma: U_t contains a bad vertex);
  - Lemma 4.5 (meeting lemma: b serves at most (n − r) + C(r,2) disjoint blocks);
  - Theorem 4.6 (quadratic stability: Λ' ≤ 11[(2n³ − 32n + 24)D/(n−6) + (2n² − 2n + 1)p]) and Corollary 4.7;
  - §5: Conjecture 5.1 (linear stability; C ≥ 7 is forced in every Q_n), Conjecture 5.2 (local weight), Proposition 5.3 (5.2 ⟹ 5.1), and §5.3 (the exact n² barrier);
  - §7 (BHS C1–C7 transcribed; the spectral hole constraint) and §8 (what failed or was not attempted, task by task).
- `research/S033_OPERATION_EVERY_DIMENSION.md`, Theorems 2, 3 and 3.5 and Proposition 2.5 (p(L), b(L)).
- `research/PRIOR_ART_ASYMPTOTICS.md`, including the S034 additions. Note which formulas are "as quoted" and unverified.
- The S034 sections of `research/THEOREM_REGISTER.md`, `research/OPEN_QUESTIONS.md` and `research/CORRECTIONS.md`.
- Code: `research/verification/s034/`:
  - `s034lib.py`;
  - `stability.py` and `stability_paths.py` (window, meeting lemma and charging checks);
  - `barrier_data.py` (the V(B) and W(B) evidence tables);
  - `run_all.sh`, which regenerates the Q5 lists into `$TMPDIR/s034build/lists`.

## State of the problem after S034

Conventions: s(n) counts **edges** of a longest snake (induced path) of Q_n, and c(n) is the length of a longest coil (induced cycle). Set sizes are vertex counts. N = 2^(n−1). For S ⊆ V(Q_n), T is the exterior and D = N − |S| is the deficit. For x ∈ T: r(x) and σ(x) are the numbers of T- and S-neighbours, and e(x) = Σ_{u∈N_S(x)}(2 − deg_S u). Λ' is the number of vertices of S on path components plus those on cycles that are neither 4-cycles nor standard octagons (word abcdabcd); p is the number of path components.

- **Bounds.**
  - Upper: Huang gives s(n) + 1 <= N. Every published refinement is for coils and keeps the leading constant 1/2. The strongest is BHS: N(1 − 1/(30√(3n)) + O(1/n)).
  - Lower: s(n) >= (17/48)2^n for n >= 21 (Taylor).
  - Exact values: s(1..8) = 1, 2, 4, 7, 13, 26, 50, 98, and 191 <= s(9) <= 240 (repository).
  - **No constant below 1/2 is known (question (U)).**
- **Proved in S034, every n.**
  - The only 2-regular sets of size exactly N (n >= 5) are the square halves and H_n.
  - Every Δ <= 2 set has all but O(n²(D + p)) of its vertices on 4-cycles and standard octagons. Hence c(n), s(n) + 1 <= N(1 − 1/(22n²) + O(n^(−3))).
- **The exact barrier (S034 §5.3).** Two facts each cost a factor n.
  - The bad exterior mass is Σ_T(r−2) = 2(n−2)D − 2p, an identity: about 2nD.
  - The pointwise spectral weight is w(x) = (r(x) − 2)/n + O(1/n): it carries no more than the exterior degree. One bad vertex may serve up to about n disjoint blocks.
- **The open core.**
  - Conjecture 5.1 (linear stability): Λ' <= C·D + poly(n)·p with C absolute. It gives c(n) <= (C/(C+1))2^(n−1) and (U) for snakes. C = 7 would be sharp: parity products of the 480 disjoint 14-coil pairs of Q5 give density 7/16 and Λ'/D = 7 in every dimension.
  - Conjecture 5.2 (local weight): V(B) := Σ_{b∈U(B)} w(b)/((n − r(b)) + C(r(b),2)) >= c for every non-standard block B. It implies 5.1 with C = 22/c (Proposition 5.3).
  - Evidence: min V(B) >= 0.61 on the Q7/Q8 lifts, but decreasing from n = 7 to n = 8.

## Owner rules for this session

- **General theory first.** Every principal result should be a statement for all n (or all n >= n_0), or an exact barrier stated for all n. Single dimensions are calibration.
- Mathematics, not the solver/enumeration route. Proofs must be human-readable.
- Computation is limited to:
  - verifying explicit objects or constructions given by a rule (in any dimension), not found by search;
  - exact certificate arithmetic;
  - small exhaustive checks of stated lemmas in small dimensions (n <= 6, or bounded local configurations).
- A small LP used only to find a dual certificate, which is then verified in exact rational arithmetic, counts as certificate arithmetic. Keep it small, record the exact certificate, and ask the owner before anything that runs longer than a few minutes.
- Every computer-assisted lemma must be validated by an independent brute force and labelled as computer-assisted.
- No snake or coil search in any cube.
- No SAT/ILP, annealing, beam search or open-ended DFS.
- Two Q6 enumerations need the owner's approval before they are run or restarted:
  - the Q6 enumeration of 2-regular sets with >= 30 vertices (stopped at the 4-minute cap in S034);
  - the complete enumeration of Q6 exact halves with Δ <= 2 (stopped in S033).
- Reading papers (arXiv, journals) is allowed. Downloads of external data banks need owner approval (AGENTS.md S027). That includes published snake witnesses and Taylor's path files.
- No external contact or submission without owner approval.

## Objective (principal outcome)

**Prove linear stability (Conjecture 5.1), and hence (U) for coils and snakes.** The preferred route is the local weight conjecture (5.2). Any route that brings the D-coefficient of Theorem 4.6 down from order n² to an absolute constant will do.

Failing that, there are two acceptable outcomes:
- prove an intermediate theorem with D-coefficient O(n) or O(n^(3/2)), and state the exact remaining gap;
- refute Conjecture 5.1 by an explicit rule-defined family with Λ'/D → ∞. That would show that component length alone cannot give (U) through local windows.

Pursue the following lines, combine them, red-team, and record the exact barrier of any line that stalls before pivoting.

## Tasks

### 1. Local √n-eigenvectors (Conjecture 5.2)
- K, the n-eigenspace of A_T², consists of vectors h ∈ ℝ^T with Bh = 0. For any g on V(Q_n), (√n I + A)g is a √n-eigenvector of A, and it lies in K when its support is in T. For example, (√n I + A)e_v lies in K when v and all its neighbours are in T.
- For a unit f supported near a block, ‖P_K f‖² >= ⟨f, (A_T⁴ − 4A_T²) f⟩/(n(n−4)) (proof of Lemma 4.1). Derive the off-diagonal entries (A_T⁴ − 4A_T²)_xy from local counts (signed walks of length 4 and 2 in T, with every square negative). This is the order-2 off-diagonal analogue of Lemma 1.1.
- Then look for test vectors f supported in U(B) ∪ N_T(U(B)) whose Rayleigh quotient is >= c·n². Since tr(P_K P_X) >= ⟨f, P_K f⟩ for f supported in X, this would give V(B) >= c' once overlaps are controlled.
- Natural candidates:
  - signed indicator vectors of the bad vertices that the window lemma produces;
  - the corner vertices y_t;
  - lateral copies of the failed octagon.
- Check every candidate against the Q5 data and the S034 lifts before trying to prove it.

### 2. Order-n stability (intermediate theorem)
Lower the D-coefficient of Theorem 4.6 from 22n² to O(n). There are two sub-routes.
- (a) **Average multiplicity.** Show that a bad vertex with r = 3 serves O(1) non-standard blocks on average. Refine Lemma 4.5 using the structure of M_b = N_S(b) ∪ P_b and the local rules; most of N_S(b) should lie on standard pieces.
- (b) **Local excess.** Show that every non-standard block has Σ_{b∈U(B)} |r(b) − 2| >= c·n. In the lifts the minimum is >= 35 at n = 7. Track which hypothesis of Lemma 4.3 fails, and show that each failure forces many bad vertices: the failed square rule propagates along the n − 2 lateral directions.

Either sub-route, combined with Lemma 4.2, gives D-coefficient O(n), so c(n) <= N(1 − c/n). That is already of Snevily type, and it would be **new for snakes**.

### 3. Red-team Conjecture 5.1
- Try to build, by explicit rule, Δ <= 2 sets with Λ'/D large. Candidates:
  - parity products and Gray-layered joins (S033 Theorem 5) of Q5/Q6 objects;
  - S027 doubling;
  - "twisted" octagon halves in which one 4-face is re-split.

  Compute Λ'/D exactly, by rule, for n <= 12.
- Decide by hand, or by a bounded enumeration **after asking the owner**, whether Q6 has a 30-vertex 2-regular set with only non-standard long cycles. Such a set would force C >= 15.

### 4. Partitions into two Δ <= 2 classes
- Extend Theorem 2.10 to partitions of V(Q_n) into two induced classes of maximum degree <= 2. This classifies the Δ <= 2 exact halves for n >= 7 (Corollary 1.4(a)).
- Path components occur in every n: parity products of the Q5 half [4p 4p 4p 4p] with its complement.
- The endpoint analysis needed is exactly what a snake version of stability will use.

### 5. Small-n hand proofs
- Give a hand proof that 2-regular exact halves of Q5 and Q6 have 2-regular complements. Lemma 1.2 leaves only r = 3 with q = 0, plus c = 4 in Q6. This would make Theorem 2.11 computer-free.
- Decide Δ <= 2 degree duality at n = 6.

### 6. BHS LP with S034 inputs (certificate arithmetic)
- Add the spectral hole constraint y_(n−1) + 2y_n <= 8(n−3)D/(n−6) (S034 §7) to the BHS LP C1–C7 for 13 <= n <= 60.
- Solve small LPs only to find duals, then verify every dual certificate in exact rational arithmetic.
- Report whether the bound improves at moderate n, and why or why not.

### 7. Prior art
- Read Zémor 1997 (Combinatorica 17(2) 287–298) where accessible. State Lemma 3.2 exactly, and decide whether it holds for interior segments of snakes. If it does, record the resulting snake bound of order N/√n.
- Read Snevily 1994 (Discrete Math. 133) and Solov'eva 1987. Decide which object 3·2^(n−3) + 2 concerns, and whether their counting works for induced paths.
- Do a focused search for the partition theorem (2.10) and the classification (2.11): induced 2-regular halves, perfect "snake splits", and splits of the hypercube into two induced cycles.
- Update `research/PRIOR_ART_ASYMPTOTICS.md`.

### 8. Calibration and red-team
- Re-derive the proofs of S034 Lemmas 4.3 and 4.5 and Theorem 4.6 independently, and keep vertex and edge conventions straight.
- Check every new statement against the Q5 lists, the S034 lifts, s(1..8), c(2..8) = 4, 6, 8, 14, 26, 48, 96 and 191 <= s(9) <= 240.
- Tabulate every new bound for n = 7..60 against Solov'eva, BHS and Taylor's Table 1.
- Record every correction in `research/CORRECTIONS.md`.

## Verification and deliverables

- `research/S035_OPERATION_LOCAL_WEIGHT.md`. Contents:
  - an outcome table;
  - theorems for all n with full proofs;
  - barriers, with exact statements and the missing ingredient;
  - calibration tables;
  - failed routes;
  - corrections;
  - status labels: proved by hand / computer-assisted / evidence / conjecture.
- `research/verification/s035/`: scripts, `run_all.sh` and `logs/SHA256SUMS`. Deterministic. Small-n exhaustive checks (n <= 6), exact certificate arithmetic, and explicit rule-defined objects only.
- Updates to:
  - `research/THEOREM_REGISTER.md`, `research/OPEN_QUESTIONS.md`, `research/LOG.md`, `research/CORRECTIONS.md`, `research/MASTER_FINDINGS.md`;
  - `research/PRIOR_ART_ASYMPTOTICS.md`;
  - the S035 section of `README.md`;
  - a new self-contained `NEXT.md` (the S036 prompt).
- Commit and push on this session's own branch. Report any failure to commit or verify.
- **The final chat response must contain the full next-session prompt, ready to copy.**
