> **Status note (20 December 2026, S031).** The session numbered S031 was used for the integrality audit instead ([report](research/S031_OPERATION_INTEGRALITY_AUDIT.md)). It established **s(9) <= 239 edges** as an audited, computer-assisted proof (not Lean-formalised); the Lean/Palomar-certified bound remains 240. At the owner's instruction, S031 wrote no new next-session prompt. The Rigid Halves prompt below was not run and is kept as written: renumber it S032 if it is run, and read its "upper bound 240" as "239 audited, 240 certified".

# S031 — Operation Rigid Halves (next-session prompt, ready to execute)

**Repository:** https://github.com/jfairfaxball-348/snake-in-a-box

**Start from:** `main` (identical to branch `claude/hopeful-bohr-v0xr3q`) at merge commit `b0622e1` or later, which contains S030 (`7194322`). The ancestry is S030 → `da9c63c` (S029) → `0234178` (S028) → `a53d753` (S027).

Do not touch any of the following:
- `main`;
- `formal/`;
- `LICENSE`;
- the frozen S009 <=240 proof, its metadata or the Palomar package.

The upper bound is registered in Palomar (PALOMAR-2026-12-19-000064, version 1, from commit `c82539f`); the paper is in `papers/240-upper-bound-proof/`. On 19 December 2026 the owner approved merging the S027–S030 workstream into `main`, so `main` and `claude/hopeful-bohr-v0xr3q` now point to the same commit. Develop on this session's branch and merge into `main` only with the owner's approval. No external submission (arXiv or other) without the owner's approval.

**Read first:**
- `AGENTS.md`, especially the S027 and S028 owner instructions and compute rules.
- `README.md`.
- `research/S030_OPERATION_FOREST_RECURSION.md`, in full: Lemma 2.1, Lemma 2.3 and the saturation rule, Theorem 2.10, Theorem 3.1 and Lemmas 3.3–3.4, Theorem 4.2, Proposition 5.1, Corollary 6.4.
- `research/S029_OPERATION_CALIBRATION_LADDER.md`: §2 lemmas, §4 type lemmas 4.3–4.5, §4.4 human c = 2 certificate.
- `research/S028_OPERATION_STRATEGY_REVIEW.md` (barriers B1–B4; d_m).
- The S030 sections of `research/THEOREM_REGISTER.md`, `research/CORRECTIONS.md` and `research/OPEN_QUESTIONS.md`.
- `research/verification/s030/`: `run_all.sh`, `s030lib.py`, `satengine.py`, `lf_constructions.py`.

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

**What S030 proved.** Λ_n(k) is the maximum number of vertices of an induced linear forest (LF) with k components.
- *LF projection lemma* (halves, crossings, the glued path P, no chord at a crossing, crossing cost) and the *defect identity*: Σ_{P^τ}(2 − deg_P) = κ − (|P^{1−τ}| − |P^τ|), weighted. Both are red-teamed exhaustively in n <= 5.
- *Recursion* R_n(k) >= Λ_n(k): capacity alone gives s(9) <= 250.
- *Parity product* (Lemma 2.9): two disjoint LFs of Q_m lift to an LF of Q_{m+j}. Q4 splits into two 8-vertex 2-component LFs, so Λ_n(2^(n−3)) = 2^(n−1). Two disjoint 13-edge Q5 snakes give Λ8(8) >= 112 and Λ9(16) >= 224.
- **Theorem 2.10 (unconditional barrier).** For every valid input, R_7(1) >= 56, R_8(1) >= 112 and R_9(1) >= 224. **No counting argument that sees the halves only as linear forests can prove s(7) <= 54 or s(9) <= 222.**
- *Hand proofs* of Λ5(1) <= 14, Λ5(2) <= 14 and Λ5(3) <= 15 (two Q4 residual lemmas).
- s(6) <= 26 and c(6) <= 26 by a *classification-free* saturation certificate: 2,263 configurations and 5,385 leaves, with all inputs human. It is computer-assisted at the Q5 level and **not fully human**.
- Q7: every c passes counting. The c = 1 structure is in Proposition 5.1: |O| = 13 (6/7), budget (2, 0), chords = 64 + e(O).
- Q9: necessary conditions only. Corollary 6.4: a 193-vertex Q9 snake admits **no** 64-vertex augmentation A such that S ∪ A has maximum degree <= 3 and no cubic component (Huang interlacing). This does not close.

**The lesson of Theorem 2.10.** The structure a proof needs lives in exactly three places:
1. the saturation rule, which forces own-half degree 2 everywhere when |O| = σ + c is small;
2. connectivity and acyclicity of the lift (P is one path);
3. exterior structure (S009 profiles; Huang slack).

## Owner rules for this session (unchanged from S028–S030)

- Mathematics, not the solver/enumeration route. Proofs must be human-readable.
- Computation is limited to:
  - verifying a candidate object;
  - exact certificate arithmetic;
  - small exhaustive checks of stated lemmas, in dimensions below the target cube or on bounded local configurations.
- Every computer-assisted lemma must be validated by an independent brute force and labelled as computer-assisted.
- No snake or coil search in the target cube.
- No SAT/ILP, annealing, beam search or open-ended DFS.
- **For a Q7 rung, Q6 is below the target.** Even so, any Q6-level exhaustive computation or saturation tree larger than a few minutes on one core needs owner approval: ask first, with a size estimate. That includes the Q6 saturation tree for the Q7 c = 1 case and exact Λ6(k). Absent approval, use the published values (Λ(6) = 26 edges in the snakepit, so Λ6(k) <= 26 + k) and hand-derived bounds.
- Downloads of external data banks need owner approval (AGENTS.md S027). This includes published snake witnesses.
- No external contact or submission without owner approval.

## Objective (principal outcome)

Build the **structural layer** that Theorem 2.10 proves is necessary, and use it to:

1. make the Q6 rung **fully human**, so that s(6) <= 26 and c(6) <= 26 have no computer step;
2. **prove the Q7 c = 1 case** (S028's d_6 >= 3, without using s(7) = 50), and then as much of the Q7 rung as possible;
3. test at Q9 whether either structural ingredient (saturation rigidity, or Huang-slack augmentation coupled to S009 exterior profiles) can bite at slack 63. State exactly what is proved.

## Tasks (pursue several, combine, red-team)

### 1. Rigid-halves lemma (Q5 structure, by hand)
- Use the S030 residual method (projection to Q4, saturation rule with |O| <= 3, Lemmas 3.3–3.4) to derive the **structure** of extremal Q5 halves:
  - 14-vertex snakes (k = 1);
  - 14-vertex 2-forests;
  - the 15-vertex 3-forest.
- At V = 14 a coordinate has c <= 2 or 3. Enumerate the residual configurations by hand, as in §3 of S030.
- Target: a hand proof of S029's classification (4 / 24 / 1 orbits under Aut(Q5)), or a weaker statement that suffices. For example: "every 14-vertex Q5 snake contains the 3-cube configuration K with …" or "its exterior O (18 vertices) has the following degree profile".
- Validate every intermediate claim against the S029 lists (`research/verification/s029/lf_count.c`) by an n <= 5 brute force.

### 2. Fully human Q6
- With Task 1, rerun the S030 saturation trees (`q6_c2.py`, `q6_c34.py`) **seeded with the structure lemma**, and measure how many leaves remain.
- Aim for a tree small enough to print and check by hand: under 100 leaves per case, each a named one-line contradiction. Then write it as human prose or tables, as in S029 §4.4.
- Priority order: the (2,2) square families (1,326 + 694 configurations), then the (3,1) family, then c = 3 and (4,0).
- Deliverable: a complete human proof of s(6) <= 26 and c(6) <= 26, or the exact residual that resists, with its size.

### 3. Q7 c = 1: the pair problem (d_6 >= 3)
- **Statement to prove.** Two Q6 snakes F and G, sharing exactly one endpoint x and otherwise disjoint, with no chord at x and |F| + |G| = 52, do not exist.
- **Tools:**
  - the saturation rule at the Q6 level: |O| = 13 split 6/7, budget (2, 0), so every vertex of one type has own-half degree exactly 2;
  - the chord identity ch = 64 + e(O);
  - position parity;
  - halves of halves in Q5 with Theorem 3.1 and the Task 1 structure.
- **Line of attack.** Choose the projection coordinate of F and of G jointly. The two halves of P in Q5 are LFs whose sizes are pinned by Λ5. Look for a contradiction in the O-incidence (13 slots, the crossing needs 4).
- **If a computer step becomes necessary:**
  - first state the exact Q6-level computation;
  - give its size estimate, from the Q5 analogues in S030 `engine_control.py`;
  - **ask the owner for approval before running it**;
  - do not run it unapproved.
- **Also:** cases 2 <= c <= 7 at Q7. Theorem 2.10 says counting cannot close them, so find which ones the saturation rule closes by hand. (At Q7, |O| = 12 + c.)

### 4. Q9: test a structural ingredient at slack 63
- **(a) Huang-slack augmentation** (S030 Corollary 6.4).
  - Prove or refute: every 193-vertex snake of Q9 has an exterior set A with |A| >= 64, maximum degree <= 3 in S ∪ A and no cubic component.
  - Use S009's exterior-profile classification (which exterior S-degrees are admissible, and their counts) as the source of low-degree exterior vertices.
  - A refinement worth trying: Huang's signing makes every 4-cycle unbalanced. Characterise when an augmentation creating cycles still has λ_max < 3, for example via unbalanced cycles, which have λ < 2.
- **(b) Saturation at Q9.**
  - Quantify the rigidity of the c = 1 class: P = 192 vertices split 96/96, |O^τ| = 32, budget (1, 1).
  - Every non-crossing P-vertex has own-half degree 2 except two. State what this forces on the Q8 halves (two Q8 snakes sharing an endpoint, |F| + |G| = 193).
  - Compare with S028's d_8 >= 6, which would close the c = 1 class.
- **(c) Calibration.**
  - Run each ingredient first in Q6 and Q7. The only objects are those constructed and verified by hand in-session.
  - Downloading published witnesses needs owner approval: ask if they are needed.
- **Deliverable:** an exact statement of what is proved about 192-edge Q9 snakes, and the precise barrier.

### 5. Prior art and novelty
- Read, if accessible:
  - Kautz 1958 (IRE Trans. EC-7, 179–180);
  - Davies 1965 (IEEE Trans. EC-14, 261);
  - Adelson–Alter–Curtz 1973 (Congr. Numer. 8, 111–124);
  - Orland et al. App. D (arXiv 2607.15270): the snakepit table, and whether the parity product or Λ_n(2^(n−3)) = 2^(n−1) appears there;
  - literature on maximum induced (linear) forests in hypercubes.
- Settle the novelty of S030 Lemma 2.9, Theorem 2.10 and Theorem 3.1, and of any Task 1–2 proof.
- Refresh the listings (Leaps in Bounds; Tom Ace's minortriad).

### 6. Red-team
- Re-derive every hand proof independently.
- Validate every computer-assisted step (n <= 5, or bounded) with an independent brute force.
- Check that no step silently uses s(7) = 50 or any other value it is meant to prove.
- Record every correction in `research/CORRECTIONS.md`.

## Verification and deliverables

- `research/S031_OPERATION_RIGID_HALVES.md`. Contents:
  - an outcome table;
  - theorems with full proofs;
  - Q6 status (human or not, with the exact residual);
  - Q7 status;
  - the Q9 statement and barriers;
  - failed routes with their exact barriers;
  - status labels: proved by hand / computer-assisted / evidence / conjecture.
- `research/verification/s031/`: scripts, `run_all.sh` and `logs/SHA256SUMS`. Deterministic, n <= 5 or bounded local configurations, plus verification of explicit objects. No search in any target cube.
- Updates to:
  - `research/THEOREM_REGISTER.md`, `research/OPEN_QUESTIONS.md`, `research/LOG.md`, `research/CORRECTIONS.md`, `research/MASTER_FINDINGS.md`;
  - the S031 section of `README.md`;
  - a new self-contained `NEXT.md` (the S032 prompt).
- A commit and push on this session's branch. Report any failure to commit or verify.
- **The final chat response must contain the full next-session prompt, ready to copy.**
