# S027 — Operation Projection Lift (17 December 2026)

**Status: partial lower-bound session. No new lower bound: s(9) >= 191 (edges) is unchanged.** The upper-bound result (S009 <=240, internally kernel-certified in S025) and the Palomar handover are untouched. This work sits on branch `s027-lower-bound`; `main` is left at `c82539f` while Palomar registration is pending.

Authorization: on 17 December 2026 the owner instructed, in chat, that the next goal is to raise the lower bound for Q9. This is the explicit owner authorization for lower-bound construction that the S012 rule requires. It is recorded in AGENTS.md. Conventions: length = edges; a coil's length = its vertex count.

Compute policy followed (AGENTS.md): mathematics first; exact, deterministic, bounded computations as finite checks; no SAT/ILP and no stochastic search. The few heuristic constructors used (deterministic beam and depth-first search) are labelled heuristic below, and each ran for at most a few minutes. All code, logs and the reproduction script are in `research/verification/s027/`.

## 1. Baseline refresh (external)

- Leaps in Bounds, checked 17 Dec 2026: 191 <= s(9) <= 247. Lower bound: Orland, Fagan, Tarquini, Passaro, Manko, Heyes, Gruen, Butbaia, Tan, Gukov, arXiv:2607.15270 (v3, 30 Sep 2026). Witness: LIB blob `3da7200fece0780a94fe16fc64ed65cf218c2930`, re-validated here.
- minortriad.com/snake (17 Dec 2026), n=9: snake 191, coil 192, symmetric coil 186.
- Orland et al. method: snakepit simulated annealing with "cube surgery" (delete the contents of a random 2-, 3- or 4-subcube, refill greedily, Metropolis accept), plus endpoint wiggle and deep regrowth. It ran on GPUs at 131,072 chains per device. Their bank holds 131 classes of 191-snakes (a "continent" family with dmax 39–44 and an "island" family with dmax 52) and 1,042 classes of 190-snakes. None of the 131 admits a one-edge extension. 96 of the 190-classes close into the same 192-coil. They pose "does a 192-snake exist in Q9?" as open.
- Kunt, Koch and Park (arXiv:2611.25268) give exact IP values for d <= 8, including the coil maxima 8, 14, 26, 48, 96 for Q4–Q8. They have no Q9 result.
- The record table shows an anomaly (heuristic only). Gap s(n) − c(n) using the best known values:

| n | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|
| s(n) | 7 | 13 | 26 | 50 | 98 | 191 | 379 | 750 | 1480 | 2946 |
| c(n) | 8 | 14 | 26 | 48 | 96 | 192 | 374 | 740 | 1468 | 2932 |
| s−c | −1 | −1 | 0 | +2 | +2 | **−1** | +5 | +10 | +12 | +14 |

Q9 is the only dimension n >= 7 where the best known snake is shorter than the best known coil. Deleting one vertex of a coil always gives s(n) >= c(n) − 2. Exactly, s − c = +2 for n = 7 and 8. The table therefore suggests either that the Q9 snake record lags (s(9) >= 192 plausible) or that the Q9 coil record is unusually strong. This is evidence, not proof.

## 2. Collatz machinery: what was transferred, and its lower-bound form

The repository records (S001 §Historical, S003, S004 §5, S007, S008) show what was transferred from Collatz-Descent-Gap RL122/RL123 (archive `23f58a9f…`): the run-fibre packing and distinct-state mechanism, with its scope caveats. Fix free coordinates J with |J| = k. Fibres are the cosets of span(e_j : j in J), and A_f is the set of snake offsets in fibre f. For adjacent fibres f ~ g, exactly |A_f ∩ A_g| snake edges join them. Hence

  sum over g~f of max(0, h_f + h_g − 2^k) <= 2v_f − p_f.

The upper-bound programme used this as a joint capacity inequality (S004, S007, S008). The final S009 certificate is the local exterior-degree, owner and closure integer certificate, which these fibre constraints fed. No Collatz-specific arithmetic (CRT moduli, dyadic spacing) was transferred.

**Lower-bound form (new here).** Take k = 1, with fibres the direction-a edges. The identity is then an exact characterization rather than an inequality: Theorem 1 below. It turns snake construction in Q_n into a problem about simple, not necessarily induced, paths in Q_(n−1). This is the precise sense in which the Collatz fibre machinery carries over to construction.

## 3. Theorems (proved)

Notation: π deletes coordinate a; c_a(S) is the number of a-steps.

**Theorem 1 (Projection Theorem).** Let S = (v_0, …, v_L) be a walk of distinct vertices in Q_n. Let P = (p_0, …, p_(N−1)) be π(v_0), …, π(v_L) with each a-step's two equal images merged, and let D be the set of merged positions, so c_a(S) = |D|. Then S is a snake if and only if:
- (P1) P is a simple path in Q_(n−1);
- (P2) D contains no two consecutive positions;
- (P3) every chord {i, j} of P (j >= i+2, p_i ~ p_j) has i, j not in D and |D ∩ (i, j)| odd.

Conversely, every (P, D) satisfying (P1)–(P3), together with a starting layer bit, lifts uniquely to a snake with N + |D| − 1 edges and c_a = |D|.

*Proof.* (⇒) Suppose π(v_s) = π(v_t) with s < t and not an a-step pair. Then v_s and v_t are adjacent (they differ only in a) but not consecutive, which is a chord. So P is simple. Layers change exactly at a-steps. Hence non-D positions i < j have layers differing by |D ∩ (i, j)| mod 2. If d and d+1 are both in D, the copies (p_d, b) and (p_(d+1), b) are adjacent but not consecutive. If a chord touches a D position, that position carries both layers, so some copy pair across the chord is adjacent and non-consecutive. For a chord between non-D positions, the two copies are adjacent iff their layers agree, i.e. iff |D ∩ (i, j)| is even.
(⇐) Lifted vertices are distinct: distinct positions have distinct images, and the two copies at a D position differ in layer. Two lifted vertices at positions i < j are Q_n-adjacent only if p_i ~ p_j with equal layers. If j = i+1, (P2) leaves exactly one adjacent copy pair, which is the path step. If j >= i+2, (P3) forbids adjacency. ∎

*Machine check:* `projection_check.py` confirms (P1)–(P3) for the record 191-snake along all nine coordinates (log `projection_191.log`). Along coordinate 3 (52 uses), P has 140 vertices and 101 chords. Along coordinate 8 (2 uses), P has 190 vertices and 383 chords.

**Corollary 2 (linked halves).** Suppose c_a(S) = c. Then the two half-projections F (layer 0) and G (layer 1) are induced linear forests in Q_(n−1) with F ∩ G = the c crossing points, linked alternately into one path. There is no other constraint: F and G may be adjacent anywhere. In particular, c = 1 means two Q_(n−1) snakes sharing one endpoint and otherwise vertex-disjoint. Consequently any Q_n snake with some c_a = 1 has at most 2s(n−1) + 1 edges, which is 197 for n = 9. If some c_a = 0, it has at most s(n−1) edges.

**Lemma 3 (endpoint parity).** A snake with endpoints u, w has L ≡ d(u, w) (mod 2). So any modification fixing both endpoints changes length by an even amount. A 192-snake therefore cannot arise from a 191-snake without moving an endpoint, whereas interior surgery on a 190-snake can give 192.

**Lemma 4 (snake doubling).** Let F be a Q_(n−1) snake from x_0 and σ in Aut(Q_(n−1)) with σ(x_0) = x_0 and F ∩ σ(F) = {x_0}. Then reverse(F) followed by σ(F), lifted to the two layers, is a Q_n snake with 2|F| − 1 edges. This is Theorem 1 with D = {x_0}. WLOG x_0 = 0 and σ is a coordinate permutation.

**Lemma 5 (coil doubling; Wynn-type, k = 2, not new).** Let F be a Q_(n−1) snake from x_0 to x_1 and σ swap x_0 and x_1 with F ∩ σ(F) = {x_0, x_1}. Then F ∪ σ(F) lifts to a coil of length 2|F| in Q_n. WLOG x_0 = 0 and σ(v) = P(v) ⊕ x_1 with P(x_1) = x_1. This is the two-period case of Wynn's permuted-initial-sequence construction (arXiv:1201.1647) and of the σ-symmetric coils in the Caltech data README.

**Reversal symmetry.** If g in Aut(Q_n) maps a snake to its reverse and the edge count is even, g fixes the middle vertex: WLOG g = P, a coordinate involution, and S = P(H) reversed followed by H. If the edge count is odd, g swaps the middle edge 0–e_a: g(x) = P(x) ⊕ e_a with P(a) = a.

## 4. Exact low-dimensional values for structured classes

Exhaustive depth-first search with admissible bounds, over all conjugacy classes. Every run completed (`aborted false`; logs `doubling.log`, `coil_doubling.log`, `revsym_even.log`, `revsym_odd.log`). An independent Python brute force (`symmetric_brute.py`) reproduces every entry with base dimension <= 5.

| base n | snake doubling D(n) in Q_(n+1) | s(n+1) | coil doubling C(n) in Q_(n+1) | c(n+1) |
|---|---|---|---|---|
| 3 | 5 | 7 | 8 | 8 |
| 4 | 13 | 13 | 14 | 14 |
| 5 | 25 | 26 | 26 | 26 |
| 6 | 45 | 50 | 48 | 48 |

| n | reversal-symmetric, even (fixed middle vertex) | reversal-symmetric, odd (involution, swapped middle edge) | s(n) |
|---|---|---|---|
| 4 | 6 | 7 | 7 |
| 5 | 12 | 11 | 13 |
| 6 | 26 | 23 | 26 |
| 7 | 48 | 47 | 50 |

The unrestricted c = 1 class P1(n) is the maximum of |F| + |G| over pairs of Q_n snakes sharing only an endpoint. It gives Q_(n+1) snakes of P1(n) − 1 edges. The values below are exact (Python brute force over all induced paths from 0; `c1_pairs_brute.py`, log `c1_pairs_brute.log`):

| base n | P1(n) − 1 | s(n+1) |
|---|---|---|
| 3 | 7 | 7 |
| 4 | 13 | 13 |
| 5 | 25 | 26 |

So the c = 1 class is optimal in Q4 and Q5 but already loses one edge in Q6, matching the snake-doubling value D(5) = 25. Base n = 6 (Q7) is open.

**Findings.**
- Coil doubling is lossless for Q4–Q7. For each of these, some optimal coil has the two-period σ-symmetric form, and the record Q9 192-coil also has it.
- Every symmetric snake ansatz loses by Q7: snake doubling gives 45 against 50, and reversal symmetry gives 48 against 50.
- So symmetric snake searches are an unlikely route to 192.
- Q8 coil doubling (base n = 7) was attempted with a bounded search of 6e7 nodes per class and did not finish. The best found was 84, so whether C(7) = 96 remains open.

The doubling defect is s(n−1) − (|F| − 1), the number of edges by which the half F falls short of the base optimum. For the optimal doubled coils found it is 1 for Q4, Q5 and Q6, and 3 for Q7. The Q9 record coil (F = 96 vertices from 0 to 28, P = (0 1)(3 4)) also has defect 3. Q8 is unknown, because no doubled 96-coil has been exhibited. A 194-coil doubling would need defect 2 with x_1 of even weight. That has not been observed for n >= 7, which is a heuristic barrier only.

## 5. Census of the record witnesses

- **Record 191** (LIB). DCV (52, 33, 29, 25, 21, 19, 7, 3, 2): island family. Coordinate 8 is used twice. The layer-0 half is two paths (94 + 4 vertices) and the layer-1 half is one 94-vertex Q8 snake. It has no reversal symmetry.
- **192-coil** (Caltech `record_coils.csv`). Coordinate 8 is used twice, at positions 95 and 191, giving halves of 96/96. It is a coil doubling of a 96-vertex Q8 path from 0 to 28, with σ' = P ⊕ 28 and P = (0 1)(3 4).
- **All 100 Beam-Anchor 190s** (Caltech). Each uses coordinate 8 exactly once, at the middle, with halves of 96 and 95 vertices: c = 1 pairs as in Corollary 2. Over coordinate permutations fixing the crossing point, the largest overlap |P(F) ∩ G| is 60–64, distributed 60:9, 61:22, 62:44, 63:23, 64:2. So each pair is roughly 65% mirror-symmetric, and the overlap is scattered rather than an initial segment. None is reversal-symmetric.
- **Q10 379 record** (LIB). It uses coordinate 9 exactly once: two Q9 snakes of 190 and 188 edges sharing an endpoint. Its deficits relative to s(9) >= 191 are 1 and 3. The analogous Q8 split that would give 192 is 96 + 95 edges (deficits 2 and 3). The best known Q8 split is 95 + 94.
- **Q6/Q7/Q8 records** (LIB). Minimum coordinate counts are 2, 2 and 4, so optimal low-dimensional snakes are not c = 1 pairs.

## 6. Exact local-optimality certificates (new negative results)

Tool: `sib` (Rust), exhaustive DFS with admissible region-parity bounds. It was validated against brute force on 160 random Q5/Q6 snakes with 0 mismatches (`validate_brute.log`). "Window" means consecutive vertices removed. All runs below completed with no node-limit abort.

1. **Record 191 snake.** No interior replacement of up to 50 consecutive vertices lengthens it; by Lemma 3 the gain would have to be 2. No simultaneous regrowth of both ends after retracting a + b <= 40 vertices lengthens it. A run at a + b <= 60 was stopped at 966 s and is not claimed.
2. **192-coil.**
   - Deleting any cyclic window of 1–48 vertices and then exactly regrowing both new ends gives at most a 191-edge snake. That length is already reached at window 2.
   - The coil is rigid: no equal-length replacement of a window of up to 32 vertices gives a different coil.
   - A run with windows up to 72 hit its 1,200 s cap and is not claimed.
3. **All 100 Beam-Anchor 190s.** No interior replacement of up to 44 vertices (which would give +2, i.e. 192), and no two-end regrowth with retraction up to 24 (which would give 191).
4. **Snake-to-coil closure** (retract up to W, then bridge exactly):
   - Q7 50-snake: best 46-coil (W <= 20).
   - Q8 98-snake: best 90-coil (W <= 24).
   - Q9 191-snake: no closure at all for W <= 24.

   Optimal snakes are therefore not local modifications of optimal coils. The snake-over-coil gain in Q7 and Q8 is global.

**Consequence.** Any 192-snake must differ from the record 191, the 192-coil and every Beam-Anchor 190 in more than these window sizes. It is a genuinely new class, consistent with Orland et al.'s bank-saturation finding.

## 7. Heuristic structured attempts (negative; no claims)

All deterministic and bounded:
- c = 1 completion of the optimal Q8 98-snake (find the longest G in Q8 − F from an endpoint):
  - DFS, 3e8 nodes: G <= 76.
  - Beam, width 2,000: G = 84, i.e. 182 edges.
- Beam half completion reproduces the Beam-Anchor halves (95 and 96).
- Alternating half rebuild (fix F, rebuild G, then swap) on all 100 Beam-Anchor 190s: no gain at width 4,000 over 2 rounds, nor at width 25,000 on one case. Every pair stays at 190.
- Two-root rebuild of the layer-0 half with the layer-1 path fixed (c = 2 opening):
  - 192-coil: at most 95, i.e. 190 edges.
  - Record 191: at most 98, i.e. 191 edges. Nothing is gained over the original.

## 8. Barriers and assessment

- B1 (locality): all published objects are exact local optima for windows of 44–50 vertices. A 192 would need a global change.
- B2 (symmetry): exhaustive low-dimensional data shows symmetric snake ansätze lose by Q7.
- B3 (c = 1 saturation): the best known Q8 split is 96 + 95 vertices, and half-exchange with the partner fixed saturates.
- B4 (coil route): coil doubling is lossless through Q7, but a 194-coil would need an unobserved doubling defect of 2.
- B5 (resources): Orland-scale GPU annealing has saturated generic local search. Any further progress needs a structural ansatz (Theorem 1 gives the language for one) or owner-authorized compute.

## 9. Provenance and limitations

- External data is not vendored. `fetch_inputs.py` pins git blobs:
  - LIB commit `8c54c102…`; blobs 191 `3da7200f…`, 98 `56a06152…`, 50 `d829351c…`, 26 `f2a2614b…`;
  - Caltech commit `46c76539…`; `record_coils.csv` blob `524b75cf…`, `beam_anchor_dim9_190.csv` blob `ae26bcfe…`. The Caltech repository has no licence file.
- The full Caltech 191 and 190 banks (`record_snakes.csv.zip`, 16.7 MB) were not downloaded, pending owner approval. The certificates in §6 therefore cover the published 191, the 192-coil and the 100 Beam-Anchor 190s only.
- Theorem 1 is a natural reformulation. It was not found stated in the sources checked (Orland et al., Kunt et al., and the LIB and minortriad pages), but no full literature review was done, so no novelty is claimed. Lemma 5 is known.
- No Lean formalization of S027 material was attempted.
