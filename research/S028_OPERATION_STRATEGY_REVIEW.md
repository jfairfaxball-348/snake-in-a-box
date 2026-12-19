# S028 — Operation Strategy Review (18 December 2026)

**Status: planning session for the lower-bound / exact-value workstream. It adds three elementary proved observations (barriers B1–B3), one reformulation (B4), and a deterministic check script. No new bound.**

- External bounds: 191 <= s(9) <= 247 (Leaps in Bounds).
- Repository bounds: 191 <= s(9) <= 240 edges (S009, kernel-certified in S025).
- The upper-bound proof, `formal/`, the metadata and the Palomar package are untouched.
- `main` is left at `c82539f` while Palomar registration and the arXiv submission of the upper-bound paper proceed.
- This work is on branch `claude/elegant-newton-u4d93r`, which is `s027-lower-bound` (a53d753) plus this commit.

Conventions: length means edges, and a coil's length is its vertex count.

## 1. Owner decisions (chat, 18 December 2026)

- The owner reviewed S027 and does not want the solver/enumeration route: "I'm reluctant to start another big computer search."
- The next step is to raise the lower bound, or to prove that s(9) equals a known number.
- **Chosen approach: calibration ladder.**
  - Take a snake length known not to exist in a smaller cube, for example a 14-edge snake in Q5 or a 27-edge snake in Q6.
  - Prove by human mathematics, by contradiction, that it cannot exist.
  - Then test whether the argument scales to a 192-edge snake in Q9.
- Work aimed at s(9) <= 191 (upper-bound direction) is authorized as a separate track. The frozen S009 <=240 proof and the Palomar package stay untouched.
- The owner said: "Change whatever you need to in the repo."

These decisions are recorded in AGENTS.md (S028 section).

## 2. Review of S027

**Proved and reusable:**
- T1, the Projection Theorem;
- C2, linked halves (if some c_a = 1, then L <= 2s(n-1)+1);
- L3, endpoint parity;
- L4/L5, the doubling lemmas (L5 is Wynn-type and known).

**Computational:**
- the symmetric-class tables (exhaustive);
- the local-optimality certificates (exhaustive DFS);
- the heuristic beam and DFS half-rebuilds (negative).

**Superseded:** S027's proposed S028 prompt ("Operation Linked Halves", preserved at `a53d753:NEXT.md`) is replaced by the owner decision above. Its tasks 4, 6 and 7 (Q8 coil-doubling search, larger DFS windows, bank certificates) were search-based.

## 3. Prior-art checks this session

- **Taylor, arXiv:2609.27483** (v1, 23 Sep 2026).
  - Method: a layered Gray-code gluing construction, Q_d = Q_20 × Q_m.
  - Bound: snakes and coils of length at least (17/48)·2^d for d >= 21.
  - Records: new records for d = 13–20, nothing for d <= 12.
  - The seed paths in Q_20 come from computer search.
  - At d = 9 the constant gives (17/48)·512 ≈ 181.
- **Abbott–Katchalski** 77·2^(d−8) (as listed on MathWorld) gives 154 at d = 9.
- **History of s(8) = 98:** the value was found heuristically in 2009–10 and proved optimal by exhaustive search (Östergård and Pettersson, Graphs Combin. 2015; OEIS A099155).
- **History of the Q9 record:** 190 is the listed record in surveys from 2021 (AAAI heuristic-search paper) and 2024 (arXiv:2409.04476). The 191 is Orland et al. 2026.
- **Not done here:** a search for computer-free proofs of s(5) = 13, s(6) = 26, c(5) = 14 and c(6) = 26. This is delegated to S029, task 1.

Every exact value from Q6 up known to this project was settled by exhaustive computation, not by a human proof. Whether a computer-free proof of s(6) = 26 or s(7) = 50 exists anywhere is open for S029.

## 4. Evidence on s(9) = 191 (heuristic, not proof)

**Correction of an argument made in chat.** It was first said that "if s(9) = 191, no method can raise it", as though this were an asymmetry between the two bounds. The owner correctly noted that the same is true of any upper bound equal to the truth. The real asymmetry is in expected slack:
- 247 was a density of 0.48, against a record trend of about 0.37, so it clearly had room.
- The lower bound has no comparable expected room.

**For 191:**
- In Q7 and Q8, the heuristic records later proved optimal.
- Orland et al.'s GPU annealing saturated at 191: 131 classes of 191, none extends by one edge, and 1,042 classes of 190.
- S027 shows all published witnesses are exact local optima for windows of 44–50 vertices.

**Against 191:**
- The 190 record stood for years and still fell in 2026.
- The snake-versus-coil vertex gap (s(n)+1) − c(n) is −1, −1, 0, 0, +1, +3, +3 for n = 2..8, but 0 for the Q9 records.
- The doubling recurrences s(7) = 2s(6) − 2 and s(8) = 2s(7) − 2 would predict s(9) = 194.
- Optimal coils are symmetric through Q7 (S027), so coil search can be restricted to symmetric shapes. Optimal snakes are not, so snake search cannot use that reduction, and Q9 is where full search becomes infeasible.

**Verdict:** open, with a mild lean against 191 being the answer. B3 below sharpens what s(9) = 191 would entail.

## 5. New observations (proved)

Checks: `research/verification/s028/barriers.py`, log in `logs/barriers.log`. The script is deterministic and runs in under a second. Its brute-force inputs reproduce s(n) and c(n) for n <= 5 over all 41,186 induced paths from 0 in Q5.

### B1 — Capacity barrier

**Statement.** Fix m < n and partition Q_n into 2^(n−m) subcubes Q_m. A snake meets each subcube in an induced linear forest. Each such forest can have s(m)+1 vertices (and more, if it has several components). So any bound of the form |S| <= Σ (maximum size of a class of induced subgraphs of Q_m that contains all induced paths) is at least 2^(n−m)(s(m)+1).

**Values.** (s(m)+1)/2^m = 1, .75, .625, .5, .4375, .4219, .3984, .3867 for m = 1..8, all above 193/512 = .3770. The best possible bound by this method is 198 vertices (197 edges), the same as C2. It holds in every calibration dimension:

| n | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|
| excluded object (vertices) | 15 | 28 | 52 | 100 | 193 |
| best capacity bound | 16 | 28 | 54 | 102 | 198 |

**Consequence.** No per-subcube capacity argument, even with exact smaller values, excludes any of these objects. A contradiction must use the coupling between pieces in different subcubes. This is what makes Q5–Q8 genuine calibrations: they face the same barrier as Q9.

### B2 — Cycle-union barrier

**Statement.** Q4 splits into two disjoint induced 8-cycles C and C'. Of the 84 8-coils through 0, 12 have an induced-8-cycle complement. Example:
- C = {0000, 0001, 0010, 0101, 1010, 1101, 1110, 1111};
- C' = its complement.

Define H_n = {(h,c) ∈ Q4 × Q_(n−4) : h ∈ C if |c| is even, h ∈ C' if |c| is odd}. Then H_n is an induced 2-regular subgraph of Q_n with 2^(n−1) vertices. It is the union of 2^(n−4) pairwise non-adjacent 8-coils, each spanning four coordinates, so none lies in a Q3.

**Proof.** Take h ∈ C with |c| even.
- Flipping a Q4 coordinate gives the two C-neighbours of h. These lie in H, and the other two Q4-neighbours lie in C', not in H over even c.
- Flipping a coordinate of c makes |c| odd, and h ∉ C'.

So (h,c) has exactly two neighbours in H. The case of C' is symmetric. ∎

Checked for n = 5..9.

**S009 profile.** In Q9, all 256 complement vertices of H_9 have the S009 exterior profile (r,e,q,t) = (2,0,1,0) with K = (2,2). This profile passes S009's admissibility filter (replicated from `verify_s009.py`) and is the "A" type. H_9 is therefore excluded only by A <= 2. The proof of A <= 2 (S004 §1, case q = 1, c internal) concludes by exhibiting an 8-cycle in S, which is impossible for a path.

**Consequence.**
- Any argument whose hypotheses H_n also satisfies cannot conclude |S| < 2^(n−1). Examples are degree conditions plus local profile conditions without acyclicity or connectivity.
- The S003–S009 upper bound gets below 256 exactly through lemmas that use acyclicity (the 8-cycle exclusion) and connectivity (the closed-component traps s <= 28 and s > 33 in S004).
- Unions of longer cycles (for example the 192-coil itself) defeat any argument that detects only cycles of bounded length.

### B3 — Coil barrier

**Statement.** Deleting one vertex of a coil gives s(n) >= c(n) − 2, and coil lengths are even. Since a 192-coil is known, s(9) = 191 forces c(9) = 192. A proof of s(9) <= 191 therefore also proves that the record coil is optimal. If its argument applies to induced cycles as well as paths, it must be exactly tight on the 192-coil.

**Vertex gap.** (s(n)+1) − c(n) is 0 in Q4 and Q5, +1 in Q6, and +3 in Q7 and Q8. s(9) = 191 would mean a gap of 0 in Q9.

**Consequence.** Q5 (s = 13, c = 14) is the largest dimension below Q9 with a gap of 0. It is the structural analogue of the hypothesis s(9) = 191 and the right first calibration target. Q6 (gap +1) and Q7 (gap +3) test how endpoints gain over cycles.

### B4 — Single-crossing loss (reformulation of S027 C2)

For two Q_m snakes F and G sharing only an endpoint, let d_m = 2(s(m)+1) − max(|F|+|G|). A Q_(m+1) snake that uses some coordinate exactly once has at most 2s(m) + 1 − d_m edges.

| m | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| d_m | 2 | 2 | 2 | >= 3 | >= 3 | <= 7 (unknown) |

- d_3, d_4 and d_5 come from S027's exact P1 values.
- The bounds for m = 6 and 7 are forced by the exact values s(7) = 50 and s(8) = 98.
- For m = 8, a 192-edge snake in this class needs d_8 <= 5. The best known pairs (Beam-Anchor 96+95) have d_8 = 7.
- In the calibration dimensions, this class is excluded because d_4 = 2 > 1 (Q5) and d_5 = 2 > 0 (Q6). A human proof of these two facts is part of S029.

## 6. Decision and plan

Calibration ladder (S029), with the target order Q5 → Q6 → Q7.

At each rung, prove by contradiction, with a human-readable argument, that the next length does not exist. Prove the matching coil bound alongside. Keep a scalability ledger that marks each lemma as:
- dimension-free;
- needing an exact lower-dimensional input;
- or a case analysis that grows with n.

Then state precisely what the scaled argument gives at Q9 for 192 edges: a full contradiction, a class exclusion, or an upper-bound improvement, together with the barrier where it stops.

From B1–B3, any successful argument must:
- (a) couple pieces in different subcubes;
- (b) use acyclicity or connectivity non-locally;
- (c) treat endpoints explicitly, because snakes gain 0, +1 and +3 vertices over coils in Q5, Q6 and Q7.

Compute rule for S029:
- No search for snakes or coils in the target cube.
- Small exhaustive checks are allowed only to verify a stated lemma, in dimensions below the target or on bounded local configurations.
- Brute force may confirm known values, but no proof may depend on it.

## 7. Verification and limitations

- B1 and B3 are arithmetic from exact literature values. The values for n <= 5 were re-confirmed by brute force.
- B2 is proved above and checked for n = 5..9. Its S009 classification reproduces the verifier's filter but not the full S009 dual sum.
- The statement that B2 is excluded "only through A <= 2" means only that every other admissibility exclusion in `verify_s009.py` passes for this profile.
- No literature search for computer-free small-dimension proofs was done in this session.
- No novelty is claimed for B1–B4. B2's construction is an elementary parity lift and may be classical.
