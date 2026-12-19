# S033 — Operation Every Dimension (next-session prompt, ready to execute)

**Repository:** https://github.com/jfairfaxball-348/snake-in-a-box

**Start from:** the latest commit on branch `claude/happy-hamilton-h8w4gd`, the one that contains this `NEXT.md` and the S032-close owner instruction in `AGENTS.md`. Use `main` instead if the owner has merged it. The ancestry is S032 → S031 `99e1a24` → `9401c60` (`main` after the owner-approved merge of S027–S030).

Do not touch any of the following:
- `main`;
- `formal/`;
- `LICENSE`;
- the frozen S009 <=240 proof, its metadata or the Palomar package.

The upper bound is registered in Palomar (PALOMAR-2026-12-19-000064, from commit `c82539f`). The paper is in `papers/240-upper-bound-proof/`. Develop on this session's own branch and merge into `main` only with the owner's approval. No external contact or submission (arXiv or other) without the owner's approval.

## Why this session is different

The owner's S032-close decision (`AGENTS.md`) makes the principal goal a **general theory of the snake-in-the-box problem valid for every dimension n**. A result for one dimension only moves the frontier to the next. From now on, s(9) and the small cubes are **test cases** for general statements, not the target.

**Read first:**
- `AGENTS.md`, in full, especially the S032-close instruction and the S028 compute rules.
- `README.md` (S029–S032 sections).
- `research/S032_OPERATION_PICK_AND_GLUE.md`, in particular §4. Its statements are written for Q9, but most hold for general n:
  - Lemma 4.1 (row-sum identity);
  - Corollary 4.2 (Rayleigh budget);
  - Proposition 4.3 (singleton loads);
  - Theorem 4.5, whose general form is σ <= min((n−1)/2, n−5);
  - Corollary 4.6 (packing);
  - Proposition 4.8 (clean ladders, n >= 6);
  - Proposition 4.9 (moment blindness at n = 9).
- `research/S031_OPERATION_RIGID_HALVES.md` §4: Lemma 4.1 and Theorem 4.2 (the Huang-square criterion, valid for all n: |H| > 2^(n−1) implies ρ(D_H + A(Γ_H)) >= n) and Theorem 4.6.
- `research/S030_OPERATION_FOREST_RECURSION.md`:
  - Lemma 2.1 (LF projection), Lemma 2.3 (defect identity);
  - Lemma 2.9 (parity product: Λ_n(2^(n−3)) = 2^(n−1) for n >= 4);
  - Theorem 2.10 (no counting refinement of the projection recursion proves s(9) <= 222).
- `research/S029_OPERATION_CALIBRATION_LADDER.md` Lemma 2.2 (Huang–LF bound: every induced LF of Q_n has <= 2^(n−1) vertices).
- `research/S027_OPERATION_PROJECTION_LIFT.md` Lemmas 4–5 (snake and coil doubling).
- `research/S028_OPERATION_STRATEGY_REVIEW.md` (barriers B1–B5).
- `research/S009_OPERATION_JOINT_FACE_CLOSURE.md` (read only, never edit): the profile variables (r, e, q, t, K, M), the square-occupancy identities and the per-profile local-weight inequality. Task 2 asks which of these generalise to all n.
- The S029–S032 sections of `research/THEOREM_REGISTER.md`, `research/OPEN_QUESTIONS.md` and `research/CORRECTIONS.md`.

## State of the general problem (checked 19 December 2026 by web search and abstract reading; re-verify)

Conventions: s(n) counts the edges of a longest snake (induced path) of Q_n, and c(n) the edges of a longest coil (induced cycle). Some papers count vertices. Keep the conventions straight throughout.

- **Exact values:** s(1..8) = 1, 2, 4, 7, 13, 26, 50, 98. The ratio s(n)/2^n is 0.44, 0.41, 0.41, 0.39, 0.38 for n = 4..8, and 191/512 >= 0.373 for n = 9. Best known values for n = 9..13: 191, 379, 746, 1476 (1480 per Taylor's source), 2932 (2934).
- **The constant.** s(n) and c(n) are Θ(2^n), and the constant of proportionality is unknown (Wikipedia). It is not even known whether lim s(n)/2^n exists.
- **Lower bounds.**
  - **s(n) >= (17/48)·2^n ≈ 0.354·2^n for n >= 21**, and the same for coils. The exact form is ⌈(928503/2621440)·2^n + 683/5⌉. This is T. Taylor, arXiv 2609.27483 (September 2026), which also gives explicit records for n = 13–20, e.g. 371,711 edges in Q20.
  - It improves Abbott–Katchalski's 77/256 ≈ 0.301. Evdokimov (1969) first proved linear-in-2^n growth.
  - Method: lift two paths that share one endpoint; build a base family of 20 paths in Q20; join them across 2^m layers in reflected Gray order, with tips assigned by a 5-colouring of a conflict graph.
- **Upper bounds.**
  - Huang (2019) gives s(n) <= 2^(n−1) − 1 for n >= 5 (S029 Lemma 2.2).
  - Every refinement found so far has the form 2^(n−1)(1 − δ_n) with δ_n → 0:
    - Snevily (1994);
    - Zémor (1997, Combinatorica 17), quoted as 2^(n−1)(1 − 1/(89√n) + O(1/n));
    - K. Byrnes, E. Harley and F. Spinu, arXiv 2610.36461 (October 2026), **coils only**: S_n <= 2^(n−1)(1 − 1/(30√(3n)) + O(1/n)) for n >= 13, plus a rational-function bound that is better for 13 <= n <= 19853.
  - The Byrnes–Harley–Spinu method is an LP over complement-degree classes: y_m is the number of exterior vertices with m cycle-neighbours. It uses the square-counting identities and Zémor's "heavy segment" inequalities, with explicit analytic duals. **This is the same kind of local counting LP as S009.**
  - As far as these sources go, **no upper bound with leading constant below 1/2 is known.** The attribution of the individual bounds (which formula is Snevily's, which Zémor's) was taken from a partial reading and must be checked.
- **The repository's general-n results:**
  - Huang–LF bound (S029);
  - LF projection lemma, defect identity, parity product Λ_n(2^(n−3)) = 2^(n−1), and the recursion barrier (S030);
  - Huang-square criterion (S031);
  - load calculus, weighted isolated augmentation and clean ladders (S032);
  - doubling lemmas (S027).
  - At n = 9 specifically, S009's local-weight certificate gives 240/512 ≈ 0.469.

**The two central open questions for this programme:**
- (U) Is there an ε > 0 with **s(n) <= (1/2 − ε)·2^n for all large n**?
- (L) What is the best construction constant? It is currently 17/48.

A key reformulation: a snake has a single component, while linear forests with 2^(n−3) components reach 2^(n−1) vertices (S030). So (U) asks whether **connectivity costs a constant fraction of the cube**.

## Owner rules for this session

- **General theory first.** Every principal result should be a statement for all n, or for all n >= n_0, or an exact barrier stated for all n. Results for single dimensions count as calibration.
- Mathematics, not the solver/enumeration route. Proofs must be human-readable.
- Computation is limited to:
  - verifying explicit objects or constructions given by a rule (in any dimension), not found by search;
  - exact certificate arithmetic;
  - small exhaustive checks of stated lemmas in small dimensions (n <= 6, or bounded local configurations).
- A small LP used only to find a dual certificate, which is then verified in exact rational arithmetic, counts as certificate arithmetic. Keep it small, record the exact certificate, and ask the owner before anything that runs longer than a few minutes.
- Every computer-assisted lemma must be validated by an independent brute force and labelled as computer-assisted.
- No snake or coil search in any cube.
- No SAT/ILP, annealing, beam search or open-ended DFS.
- Reading papers (arXiv, journals) is allowed. Downloads of external data banks need owner approval (AGENTS.md S027). That includes published snake witnesses and the path files of Taylor's repository.
- No external contact or submission without owner approval.

## Objective (principal outcome)

Prove a theorem about s(n) for **all** n that advances the state of the art, aiming at (U). In order of ambition:

1. **The ε-theorem:** s(n) <= (1/2 − ε)·2^n for all large n, with an explicit ε. As far as is known this would be the first upper bound with leading constant below 1/2.
2. Failing that, a **general barrier theorem** stating exactly which classes of arguments cannot give a constant below 1/2. Candidates are:
   - local counting LPs over exterior-degree classes and square occupancies (the Zémor, Byrnes–Harley–Spinu and S009 type);
   - isolated or ladder augmentations in the Huang-square criterion.
   
   The barrier should come with the precise extra ingredient a proof must use, as S030 Theorem 2.10 did for the projection recursion.
3. As a parallel track, a **construction theorem** for (L): a general rule that turns small-dimension objects into snakes in every dimension. Either improve 17/48, or prove a structural reason why constructions of a given type cannot pass a stated constant.

Several lines must be pursued, combined, and red-teamed. If a route stalls, record its exact barrier and pivot within the session.

## Tasks

### 1. Literature baseline (short, first)
- Read arXiv 2610.36461 (Byrnes–Harley–Spinu) in full: the LP, the heavy-segment lemmas, the dual solutions and the reference list. Do the same for arXiv 2609.27483 (Taylor). Read Zémor 1997 and Snevily 1994 where accessible.
- Write `research/PRIOR_ART_ASYMPTOTICS.md`. It should contain:
  - a table of every known lower and upper bound with its exact formula, range of n, convention (edges or vertices; snakes or coils) and method;
  - the snake/coil conversions used;
  - a statement of whether any upper bound with constant < 1/2 is known.
- Compare the Byrnes–Harley–Spinu LP with S009's profile LP: which constraints does S009 have that they lack (ports, owner separation, closure), and vice versa?
- Do not claim novelty without this table.

### 2. General-n moment layer: theorem or barrier for (U)
- State and prove S009's identities for a snake S of Q_n with |S| = s vertices, for all n:
  - Σσ = (n−2)s + 2 over the exterior;
  - Σe = 2(n−1);
  - Σq = s − 2;
  - the square-occupancy counts F3 = s − 2, F2adj, F2opp and F0 (all-exterior squares);
  - Σ C(σ,2) and Σt in terms of F0;
  - the M-identity.
  
  Check each one exhaustively against the S029 Q5 lists and Q4 objects.
- Note: at s ≈ 2^(n−1) the average exterior S-degree is ≈ n − 2, so a near-half snake almost surrounds its exterior. Make this precise.
- Then decide, for the LP over these moments together with the pointwise caps (and Zémor-type heavy-segment inequalities), whether its optimum is 2^(n−1)(1 − o(1)) or (1/2 − ε)2^n:
  - **Barrier route.** Construct, for every n, moment-feasible profiles (fractional populations of exterior degrees, as in S032 Proposition 4.9) at density 1/2 − o(1). That proves no argument using only these moments gives ε.
  - **Theorem route.** Find a dual certificate valid for all n with constant < 1/2.
  - Whichever holds, identify the first additional local constraint (from S009's ports and closure, or the S032 load calculus) that changes the answer.

### 3. Huang-square route in general n
- Restate S032 §4 for general n:
  - Theorem 4.5: σ <= min((n−1)/2, n−5) with weights (1, 2);
  - Corollary 4.6 (packing);
  - Proposition 4.8 (clean ladders).
- Compute exactly what these give as n → ∞. Isolation conditions cost about n² blocked vertices per chosen vertex, so greedy selection seems to give only a deficit of order 2^n/n². Prove or refute this, and compare with Zémor's and Byrnes–Harley–Spinu's deficits of order 2^n/√n.
- Then target a **dense certificate**: a weighting of S ∪ A with |A| >= ε·2^n and ρ(D + A_Γ) < n. Use the fact that admissible S-degree grows like n/2, together with Task 2's description of the exterior degree distribution. The likely candidates are dense unions of near-clean ladders, or exterior vertices chosen by a parity or coordinate rule relative to the snake's word.
- Every row formula must be validated exhaustively in small n (Q5 snakes placed in Q6/Q7, as `research/verification/s032/huang_load.py` does).

### 4. The connectivity–size trade-off
- Λ_n(k) is the largest induced LF with k components. We know Λ_n(2^(n−3)) = 2^(n−1) (S030) and Λ_n(1) = s(n) + 1.
- Prove a general inequality of the form **Λ_n(k) <= 2^(n−1) − g(n, k)** with g of order 2^n when k <= δ·2^n. Or show it fails, by constructing LFs with o(2^n) components and 2^(n−1)(1 − o(1)) vertices, which would be a strong barrier against (U) for every LF-blind method.
- Tools:
  - the defect identity (S030 Lemma 2.3: components cost endpoint defect);
  - Huang's theorem and interlacing (the extremal sets are near parity classes, and stability versions of Huang's theorem should be searched for in the literature);
  - the projection lemma.
- Calibrate with the exact small values Λ5(1..3) = 14, 14, 15 and Λ6(2) = 28 (S029/S030).

### 5. Construction theorems for (L)
- Abstract Taylor's construction into a general lemma: a family of paths with prescribed endpoint intersection rules in Q_m, plus a Gray-order layering, gives snakes in Q_(m+j) of length ≈ λ·2^(m+j). Identify what determines λ, which is the density of the base family.
- Then either give a better base family by construction, verified as an explicit object with no search, or prove an upper limit on λ for constructions of this type.
- Combine with S027's doubling lemmas and S030's parity product. For the parity product, the question is the cost of joining 2^(n−3) path components, and the average joining loss that would beat 17/48 must be stated exactly.
- Only explicit, rule-defined objects may be verified by computer. Taylor's path files need owner approval to download.

### 6. Calibration against small n and Q9
- Every general statement must be checked against s(1..8), the S029–S032 Q5/Q6 data, and the Q9 bounds 191 <= s(9) <= 240.
- Record what each general theorem gives at n = 9..20 next to the best known values. For (L), compare with Taylor's Table 1.

### 7. Red-team and prior art
- Re-derive every proof independently.
- Check that no step assumes a value it proves.
- Keep vertex and edge conventions straight.
- Record every correction in `research/CORRECTIONS.md`.
- Do not claim first discovery without the Task 1 table.

## Verification and deliverables

- `research/S033_OPERATION_EVERY_DIMENSION.md`. Contents:
  - an outcome table;
  - theorems for all n with full proofs;
  - the barriers, with exact statements;
  - calibration tables (n <= 9 exact or known, n = 10..20 against the best known values);
  - failed routes with their exact barriers;
  - status labels: proved by hand / computer-assisted / evidence / conjecture.
- `research/PRIOR_ART_ASYMPTOTICS.md` (Task 1).
- `research/verification/s033/`: scripts, `run_all.sh` and `logs/SHA256SUMS`. Deterministic. Small-n exhaustive checks, exact certificate arithmetic, and verification of explicit rule-defined objects only.
- Updates to:
  - `research/THEOREM_REGISTER.md`, `research/OPEN_QUESTIONS.md`, `research/LOG.md`, `research/CORRECTIONS.md`, `research/MASTER_FINDINGS.md`;
  - the S033 section of `README.md`;
  - a new self-contained `NEXT.md` (the S034 prompt).
- A commit and push on this session's branch. Report any failure to commit or verify.
- **The final chat response must contain the full next-session prompt, ready to copy.**
