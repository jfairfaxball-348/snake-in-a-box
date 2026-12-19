# S031 — Operation Rigid Halves (19 December 2026)

Branch `claude/adoring-hypatia-1p8f5p`, started from `9401c60`. That commit is `main` after the owner-approved merge of S027–S030 (S030 = `7194322`).

This is the exact-value workstream, under the owner's S028 instruction:
- mathematics first;
- computation limited to verifying candidate objects, exact certificate arithmetic, and small exhaustive checks below the target cube or on bounded local configurations;
- no snake or coil search in any target cube.

`main`, `formal/`, `LICENSE`, the frozen S009 <=240 proof, its metadata and the Palomar package are untouched.

**Conventions.**
- Edge convention throughout: a snake's length is its number of edges; a coil's length is its number of edges, which equals its number of vertices.
- Λ_n(k) is measured in **vertices**.
- Notation follows S030 §2: halves F, G; crossings X = F ∩ G; glued P; O = Q_m \ (F ∪ G); F' = F \ X; type = weight mod 2.

## 0. Outcome

| Result | Status |
|---|---|
| **Classification of 14-vertex Q5 snakes with a single-use letter** (Theorem 1.3): up to symmetry, 4 explicit snakes. With the letter-once lemma, this recovers S029's 4-orbit classification. | **Proved by hand** (a Q4 residual tree, like S030 Lemma 3.4). Cross-checked exhaustively: 0/8/8/4 ordered solutions. |
| Letter-once lemma: every 14-vertex Q5 snake has letter counts (1,2,3,3,4), and its single-use letter is the middle edge (Lemma 1.2) | **Computer-assisted** (exhaustive over the 15,360 snakes, S029 lists). The hand proof is open. |
| **Typed balance identity** (Lemma 2.2): an exact identity between the O-incidences of the two halves, by type | **Proved by hand.** Red-teamed exhaustively on every LF of Q3 and Q4, and on the Q5 lists (13,1), (14,1), (14,2), (15,3): 0 violations in 835,298 (LF, direction) pairs. |
| **Lemma W and the Q6 case c = 2, fully human** (Lemma 2.3, Theorem 2.4): no 27-edge Q6 snake and no 28-coil has a direction with exactly 2 crossings | **Proved by hand.** The proof is about one page, via the Desargues graph (d = 5) and a 6-cycle mono/bichromatic count (d = 3). Checked by brute force. |
| Q6 case c = 3: a hand reduction (Proposition 2.5) to 24 labellings, all of which glue to a cycle plus a path (Proposition 2.6) | **Hand lemma + small exhaustive check** (computer-assisted, 792 → 24 → 0). It replaces S030's 832-leaf tree for this case. |
| Q6 case c = 4 (patterns (4,0), (3,1), (2,2); snakes and coils) | **Still computer-assisted** (S030 certificate). Re-run with engine v2 (rule R5 = Lemma 2.2), which is validated in Q5: 0 survivors. Lemma W alone does **not** close c = 3 or c = 4; the W-splits are recorded. |
| **s(6) <= 26 and c(6) <= 26** (Theorem 2.8) | Human for c <= 2. c = 3 is reduced to a 24-labelling check. c = 4 is computer-assisted at the Q5 level. **Not yet fully human.** |
| Q7 c = 1 (d_6 >= 3) | **Not proved.** The exact c = 1 ledger (Proposition 3.1) has one free parameter, so no contradiction follows from it. Rigidity collapse is quantified (Proposition 3.2): 0 free O-slots in Q6 c = 2, 9 in Q7 c = 1, 58 in Q9 c = 1. **Owner approval request** for a Q6-level computation: §3.3, with size estimate. Not run. |
| **Huang-square lemma and criterion** (Lemma 4.1, Theorem 4.2): λ_max(A_n[H])² <= ρ(D_H + A(Γ_H)); so \|H\| > 2^(n−1) forces ρ(D_H + A(Γ_H)) >= n, where Γ_H is the graph of distance-2 pairs with exactly one common neighbour in H | **Proved by hand.** The entry formula is checked over all 65,790 subsets of Q3 and Q4. The criterion is strictly stronger than ρ(A_H) >= √n; it implies S030 Corollary 6.4 and the Laplante–Naserasr–Sunny edge-product bound. |
| **Q9 statement** (Theorem 4.6): a 193-vertex Q9 snake admits no exterior 64-set A with ρ(D + A_Γ)[S ∪ A] < 9. In particular (Proposition 4.5) it has at most 63 "sparse pendant" exterior vertices. | **Proved** (necessary conditions). It does not close. Barrier (Proposition 4.7): counting guarantees only 49 exterior vertices of S-degree <= 4, and near-extremal objects have almost no pendant exterior vertices. |
| Calibration | Q5 (exact, exhaustive): the criterion reaches exactly Huang's slack on every orbit of (14,1), (14,2), (15,3), (13,1). Q6 (a 26-vertex in-session object): greedy augmentation reaches the slack. Q7 (a 34-vertex object): greedy reaches 29 of 30 (greedy only). |

The repository bound is unchanged: 191 <= s(9) <= 240. No new record is claimed.

**Main finding.** The structural layer that S030 Theorem 2.10 called for does exist at Q6. With O ⊆ N(X) forced, the complement W of the crossings' closed neighbourhoods lies inside P. The question then becomes a 2-colouring problem on a fixed small graph with a fixed number of path components (Lemma W), and that problem has a short human proof. It closes c = 2 completely, which is the case that carried most of S029's c = 2 certificate.

The same structure fails to close c = 3 and c = 4 on its own: the W-splits exist (§2.6). It also degrades quickly with dimension, measured by the number of free O-slots, which is 0, 9 and 58 at Q6, Q7 and Q9 (Proposition 3.2). The Huang-square criterion is a genuine strengthening of the spectral input, and it turns "s(9) <= 191" into an explicit exterior-packing question (Theorem 4.6). But no packing lemma is available: counting provides at most 49 low-degree exterior vertices.

## 1. Q5 structure (Task 1)

### Proposition 1.1 (orbits; computer-assisted, S029 lists; `q5_structure.py` (a))
Under Aut(Q5):
- the 15,360 14-vertex snakes form 4 orbits of size 3,840;
- the 63,360 14-vertex 2-forests form 24 orbits (sizes 960 ×2, 1,920 ×12, 3,840 ×10);
- the 1,920 15-vertex 3-forests form a single orbit, with components (1,7,7) and letter counts (0,2,2,4,4).

Exterior S-degree profiles are logged.

### Lemma 1.2 (letter-once; computer-assisted, `q5_structure.py` (b))
- Every 14-vertex snake of Q5 has sorted letter counts (1,2,3,3,4).
- The letter used once is always the 7th of the 13 edges, so its two halves are 7 + 7.

*Status.* Checked exhaustively over all 15,360 snakes. A hand proof would exclude the patterns with all counts >= 2: (2,2,3,3,3), (2,2,2,3,4), (2,2,2,2,5). Each has a letter with c = 2, which leads to a c = 2 residual in Q4 with |O| = 4. That casework (about 1–2 pages) is open; it is recorded for S032.

### Theorem 1.3 (single-use classification; proved by hand)
Let S be a 14-vertex snake of Q5 with a letter b used exactly once. Project along b. Then, up to Aut(Q5) and reversal:
- |F| = |G| = 7;
- F ∩ G = {x}, an end of both halves;
- in the S030 §3 notation (x = 0000, o = 1000, o' = 0100), O = {o, o', w} with w ∈ {e5, e6, e1};
- (F, G) is one of these four pairs (with a ∈ F):

| w | F | G |
|---|---|---|
| e5 | x a e1 p1 y p2 e4 | x b e3 p3 e6 p4 e2 |
| e6 | x a e5 p4 e4 p2 y | x b e3 p3 e1 p1 e2 |
| e1 | x a e5 p4 e4 p2 y | x b e3 p3 e6 p1 e2 |
| e1 | x a e2 p4 e4 p2 e3 | x b e5 p3 e6 p1 y |

*Proof.*

**Setup.**
- With c = 1, S is the F-path ending at x followed by the G-path starting at x. So x is an end of both halves.
- P has 13 vertices: 7 of the end type τ0 and 6 of the other type. Q4 has 8 vertices of each type, so |O^{τ0}| = 1 and |O^{1−τ0}| = 2.
- x has one F-neighbour and one G-neighbour, and no chord at x. So x has 2 O-neighbours, both of type 1 − type(x). Hence 1 − type(x) = 1 − τ0, so x has the end type, sits at an odd position, and |F| is odd.
- By Huang's bound in Q4, |F|, |G| <= 8 (s(4) = 7). With |F| + |G| = 14 and |F| odd, this gives |F| = |G| = 7.
- The defect identity (S030 Lemma 2.3) for type 1 − τ0: the 6 vertices of P of that type have degree sum 12, so **every odd vertex of P has own-half degree exactly 2**. Take x = 0000 even.
- WLOG O ⊇ {o, o'} = N_O(x), and O^even = {w}.
- The symmetries fixing x and {o, o'} include the swaps 1↔2 and 3↔4 (combined with F↔G where needed). The orbits of w are {y}, {e1, e2, e3, e4}, {e5}, {e6}.
- WLOG a ∈ F and b ∈ G (x's P-neighbours, one per half).
- The rules: a has exactly one F-neighbour in {e1, e2, e5} \ {w}, b has exactly one G-neighbour in {e3, e4, e5} \ {w}, and every p_i has exactly two own-half neighbours. The adjacency table is S030 §3.

**w = y.**
- *e5 ∈ F.* Then e1, e2 ∈ G, and by 1↔2 we may take e3 ∈ G and e4 ∈ F. Next:
  - p1 (neighbours e1, e2 ∈ G, e6, y ∈ O) forces p1 ∈ G and e6 ∈ F.
  - p2 (e3 ∈ G, e4 ∈ F, e6 ∈ F) forces p2 ∈ F.
  - p4 (e2 ∈ G, e4, e5, e6 ∈ F) has F-degree 3 or G-degree 1. Contradiction.
- *e5 ∈ G.* Then e3, e4 ∈ F, and we may take e1 ∈ F and e2 ∈ G. Next:
  - p2 forces p2 ∈ F and e6 ∈ G.
  - p4 (e2, e5, e6 ∈ G, e4 ∈ F) gives a contradiction.

**w = e5.**
- By 1↔2, take e1 ∈ F and e2 ∈ G. Exactly one of e3, e4 is in G.
- p1 (e1 ∈ F, e2 ∈ G, y, e6) has exactly one own-half neighbour among {y, e6} whichever half it is in. So y and e6 lie in different halves.
- *(i) e3 ∈ G, e4 ∈ F.*
  - p3 (e1 ∈ F, e3 ∈ G, e6) and p4 (e2 ∈ G, e4 ∈ F, e6) both lie in the half of e6.
  - Since |F| = |G| = 7, the remaining vertices are forced:
    - e6 ∈ F gives F = x a e1 p3 e6 p4 e4 and G = x b e3 p2 y p1 e2;
    - e6 ∈ G gives F = x a e1 p1 y p2 e4 and G = x b e3 p3 e6 p4 e2.
  - Both are induced 7-paths (the adjacency table checks every non-edge).
- *(ii) e3 ∈ F, e4 ∈ G.*
  - p3 (e1, e3 ∈ F) forces p3 ∈ F and e6 ∈ G.
  - p4 (e2, e4, e6 ∈ G) has G-degree 3 or F-degree 0. Contradiction.
- The map 3↔4 followed by F↔G carries the second solution of (i) to the first, so w = e5 is one class.

**w = e6.** Here p1, p2, p3, p4 each have three P-neighbours, so each lies in the majority half of its neighbours, which are not all in one half.
- *e5 ∈ F.* Then e1, e2 ∈ G. p1 forces y ∈ F. By 1↔2, take e3 ∈ G and e4 ∈ F. Then:
  - p2 ∈ F, p3 ∈ G, p4 ∈ F;
  - F = x a e5 p4 e4 p2 y and G = x b e3 p3 e1 p1 e2.
- *e5 ∈ G.* Then e3, e4 ∈ F. Take e1 ∈ F and e2 ∈ G. Then:
  - p2 ∈ F and y ∈ G, p1 ∈ G, p3 ∈ F, p4 ∈ G;
  - F = x a e1 p3 e3 p2 e4 and G = x b e5 p4 e2 p1 y.
  - This is the image of the first solution under 3↔4 with F↔G.

**w = e1.** No symmetry remains.
- *e5 ∈ F.* Then e2 ∈ G, and exactly one of e3, e4 is in G.
  - *e3 ∈ G, e4 ∈ F.* p4 (e2 ∈ G, e4, e5 ∈ F, e6) forces e6 ∈ G. Then:
    - p3 ∈ G;
    - p2 forces y ∈ F, and p1 ∈ G;
    - |G| = 7 forces p2, p4 ∈ F;
    - F = x a e5 p4 e4 p2 y and G = x b e3 p3 e6 p1 e2.
  - *e3 ∈ F, e4 ∈ G.* p3 (e3, e5 ∈ F) forces e6 ∈ G. Then p4 (e2, e4, e6 ∈ G) gives a contradiction.
- *e5 ∈ G.* Then e2 ∈ F and e3, e4 ∈ F. Then:
  - p4 forces e6 ∈ G, so p3 ∈ G;
  - p2 forces y ∈ G, so p1 ∈ G;
  - p2, p4 ∈ F;
  - F = x a e2 p4 e4 p2 e3 and G = x b e5 p3 e6 p1 y.

So there are at most four classes. ∎

*Checks* (`q5_structure.py` (c)). With a ∈ F not normalised, the exhaustive Q4 labellings give 0 / 8 / 8 / 4 ordered (F, G) pairs for w = y, e5, e6, e1. These are exactly the images of the table under the stated symmetries. With Lemma 1.2 and Proposition 1.1 (4 orbits), the four classes are the four Aut(Q5)-orbits.

**Corollary 1.4.** S029's 4-orbit classification of 14-vertex Q5 snakes is proved by hand, modulo Lemma 1.2. The remaining computer step for the snake classification is now just the letter-once lemma.

*The c = 2 letter* (`q5_structure.py` (d)). Every snake has exactly one letter used twice:
- 15,360 (snake, letter) pairs;
- the two crossings have the same type in 7,680 and opposite types in 7,680;
- there are 4 classes up to Aut(Q4) × reversal, with segment sizes (2,8,4) twice and (3,7,4) twice.

## 2. Q6 (Task 2)

### Lemma 2.1 (W-form identity; trivial)
For any graph W and any partition W = A ⊔ B:
Σ_{v∈A} deg_W(v) − Σ_{v∈B} deg_W(v) = 2(e(A) − e(B)).

*Proof.* Both sides count e(A, B) twice, with opposite signs. ∎

### Lemma 2.2 (typed balance identity; proved)
Let T be an induced LF of Q_n, projected along a coordinate with c >= 1 crossings, with m = n − 1. For each type τ:

D_τ := e(F'_τ, O) − e(G'_{1−τ}, O) = m(|F| − c − |P'^{1−τ}|) − (e(F) − e(G)) + e_F(X_τ) − e_G(X_{1−τ}),

where:
- P' = P \ X;
- e_F(X_τ) is the sum of the F-degrees of the type-τ crossings.

The untyped sum is:
e(F', O) − e(G', O) = (m − 2)(|F| − |G|) + 2(k_F − k_G) + (e_F(X) − e_G(X)).

*Proof.*
- A vertex v ∈ F' has m = deg_F(v) + o(v) + ch(v), where o(v) counts O-neighbours and ch(v) counts G'-neighbours. A neighbour of v in X is an F-edge, because F is induced.
- Sum over F'_τ and over G'_{1−τ}. The chord terms count the same F'_τ–G'_{1−τ} edges, so they cancel.
- Σ_{F'_τ} deg_F = e(F) − e_F(X_τ), because F is bipartite and every F-edge has exactly one type-τ end. Likewise Σ_{G'_{1−τ}} deg_G = e(G) − e_G(X_{1−τ}).
- Finally, |F'_τ| − |G'_{1−τ}| = |F'| − |P'^{1−τ}|. ∎

*Red-team* (`balance_check.py`). Exhaustive over:
- every induced LF of Q3 (172) and Q4 (14,910), in every direction with c >= 1;
- every Q5 LF in the lists (13,1), (14,1), (14,2), (15,3).

In total 835,298 (LF, direction) pairs, 0 violations.

*As a pruning rule* (engine v2, rule R5, interval relaxation; `satengine2.py`) it is weak:
- c = 2 snake: 413 → 386 leaves;
- c = 3: 832 → 835;
- (4,0) snake: 530 → 498;
- (2,2) snake: 1,723 → 1,689.

Its value is as a global hand identity, not as local pruning.

### Lemma 2.3 (Lemma W; proved by hand)
Let x, y ∈ Q5 with d(x, y) ∈ {3, 5}, and W := Q5 \ (N[x] ∪ N[y]), which has 20 vertices. There is no partition W = F_W ⊔ G_W into two induced linear forests with 10 vertices each and k(F_W) + k(G_W) <= 3.

*Proof, d = 5* (x = 00000, y = 11111).
- **Structure.** W is the weight-2 and weight-3 vertices: the incidence graph of the 10 edges and 10 triangles of K5, with inclusion as adjacency. This is the Desargues graph. It is cubic, so by Lemma 2.1, e(F_W) = e(G_W), hence k_F = k_G, hence both equal 1. So F_W and G_W are induced 10-vertex paths, and every vertex has 1 or 2 same-side neighbours.
- **No monochromatic triangle.** Call the K5-edges in F the set A, and those in G the set B. A triangle in F has 1 or 2 of its edges in F; a triangle in G has 1 or 2 in G. Either way, **every triangle has 1 or 2 A-edges**, so (A, B) has no monochromatic triangle.
  - At a vertex of K5 with 3 edges of one colour, the three far ends would close a triangle.
  - So both colour classes are 2-regular and triangle-free: A and B are complementary 5-cycles. Take A = 01, 12, 23, 34, 40.
- **Triangle types.** The triangles with two A-edges are the five "angles" {i−1, i, i+1}. The other five (type II: 013, 124, 023, 134, 024) have one A-edge.
- **Counting.** F_W has the 5 A-edges and 5 triangles, with α angles. Then 9 = e(F_W) = Σ_{t∈F} |t ∩ A| = 2α + (5 − α), so α = 4. Hence F contains 4 angles, which leaves exactly one angle in G (rotate it to 012), and one type-II triangle t.
- **Locating t.** The A-edges 23, 34 and 40 each already lie in two F-angles. So t ∉ {023, 134, 024}, otherwise one of them has F-degree 3. Hence t ∈ {013, 124}, and the type-II triangles 023 and 024 are both in G.
- **Contradiction.** The B-edge 02 then lies in the three G-triangles 012, 023 and 024, so its G-degree is 3. ∎

*Proof, d = 3* (x = 0, y = (111|00); coordinates T = {1,2,3} and U = {4,5}; vertices written (t|u)).
- **Structure.** W consists of:
  - three 6-cycles C^u = M × {u} for u ∈ {10, 01, 11}, where M is the middle layer of the 3-cube on T;
  - two hubs h = (000|11) and z = (111|11).
- The columns (t|10)–(t|11)–(t|01) are edges.
- h is adjacent to the three weight-1 vertices of C^11, and z to the three weight-2 vertices.
- Degrees are 5 on C^11 and 3 everywhere else. There are no other edges: C^10–C^01, layer–hub and hub–hub pairs are at distance >= 2.
- **(1) Parity.** By Lemma 2.1, 2(|F ∩ C^11| − |G ∩ C^11|) = 2(e(F_W) − e(G_W)) = 2(k_G − k_F). The left side is even and |C^11| = 6, so k_G − k_F is even. Hence (k_F, k_G) = (1, 1) and C^11 splits 3/3. Every vertex has same-side degree 1 or 2, and there are exactly 4 path-ends.
- **(2) Bichromatic count.** Let b_u be the number of bichromatic edges on C^u, ε_u the number of path-ends in C^u, and ε_h, ε_z those at the hubs. Counting same-side degrees layer by layer:
  - For C^10: 12 − ε_10 = 2(6 − b_10) + col_10, where col_10 is the number of same-side column edges at C^10. So col_10 = 2b_10 − ε_10, and likewise for C^01.
  - For C^11: 12 − ε_11 = 2(6 − b_11) + col_10 + col_01 + (4 − ε_h − ε_z).
  - Since Σε = 4, this gives **b_11 = b_10 + b_01 + ε_11**.
  - A cycle has an even, positive number of colour changes, because no side contains a cycle. So b_10, b_01 >= 2 and b_11 ∈ {4, 6}.
- **(3) b_11 = 6 is impossible.** Then C^11 alternates, and the weight classes alternate around M. So all three weight-1 vertices lie on one side, and h has same-side degree 3 or 0. Hence b_11 = 4, b_10 = b_01 = 2 and ε_11 = 0: every C^11 vertex has same-side degree exactly 2.
- **(4) Pieces.** On each side, the pieces are:
  - two C^11 arcs, of sizes 2 and 1;
  - one arc in each of C^10 and C^01;
  - that side's hubs.
  
  Non-C^11 pieces attach only to C^11 arcs, and the two C^11 arcs of a side are not adjacent. So along each path the pieces alternate, giving at most 3 non-C^11 pieces. Hence each side has at most one hub, and **exactly one**. By F↔G we may take h ∈ F and z ∈ G.
- **(5) The two cases.** Number C^11 as p0..p5 = e1, e1+e2, e2, e2+e3, e3, e1+e3 (weight 1 at even positions). Write q_i and r_i for the column partners in C^10 and C^01. Up to S3 on T, F's 2-arc is {p0, p1}, and its single vertex is p3 (Option A) or p4 (Option B). Every p_i has same-side degree exactly 2, and every layer vertex has 1 or 2.
  - **Option A**, F ∩ C^11 = {p0, p1, p3}.
    - p0 already has F-neighbours p1 and h, so q0, r0 ∈ G.
    - p3 has no F-neighbour in C^11 ∪ {z}, so q3, r3 ∈ F.
    - p2 ∈ G has no G-neighbour in C^11 ∪ {h}, so q2, r2 ∈ G.
    - p5 ∈ G has G-neighbours p4 and z, so q5, r5 ∈ F.
    - With b_10 = 2, C^10 is the G-arc {q0, q1, q2} and the F-arc {q3, q4, q5}, and C^01 likewise. Then p1 has only one F-neighbour (p0). Contradiction.
  - **Option B**, F ∩ C^11 = {p0, p1, p4}.
    - p0 forces q0, r0 ∈ G, and p3 forces q3, r3 ∈ F.
    - p1, p4, p2 and p5 each need exactly one of their two column partners on their own side. So r_i is the opposite colour of q_i for i ∈ {1, 2, 4, 5}.
    - The arcs force (q1, q2) and (q4, q5) to be constant, and by the symmetry 4↔5 we may take (q1, q2) = (G, G).
    - If (q4, q5) = (F, F), then q4 has the F-neighbours q3, q5 and p4: degree 3.
    - If (q4, q5) = (G, G), then q3 has no F-neighbour: an isolated vertex.
    - Contradiction. ∎

*Checks* (`lemma_w.py`). Brute force over all partitions of W into two induced 10-vertex LFs:

| d | (k_F, k_G) counts |
|---|---|
| 5 | (2,2):210, (3,3):4110, (4,4):8110, (5,5):5496, (6,6):1515, (7,7):140, (8,8):30, (10,10):1 |
| 3 | (1,3):36, (2,2):12, (2,4):84, (3,3):228, (3,5):168, (4,4):229, (4,6):150, (5,5):228, (6,6):48, (7,7):14, (8,8):12, (10,10):1 |

None has k_F + k_G <= 3. The structural facts used (Desargues graph, the layer and hub structure, the degrees) are asserted in the script.

Note that in d = 3, the unrestricted (1,3) splits exist (36), so step (1) of the proof is essential.

### Theorem 2.4 (Q6, c = 2, fully human)
No 28-vertex snake (27 edges) and no 28-vertex coil of Q6 has a coordinate with exactly two crossings.

*Proof.*
- Take such a coordinate, with crossings x and y.
- **Snake halves.** For a snake, |F| + |G| = 28 with component counts (2, 1). By Theorem S030 3.1 (Λ5(1) = Λ5(2) = 14) the halves are 14 + 14.
- **Coil halves.** For a coil, the halves are 14 + 14 with components (1, 1).
- **Capacities.** |O| = 6, and |O^0| = |O^1| = 3, because P (26 vertices, a path or a cycle) is balanced.
- **Crossings.** Each crossing has P-degree 2, one neighbour in each half, and no chord. If it had F-degree 0 it would need 4 O-neighbours, more than 3. So each crossing has exactly 3 O-neighbours, all of the opposite type.
- **Opposite types.** Two distinct vertices have at most 2 common neighbours, so x and y have opposite types and N_O(x) ∪ N_O(y) = O. X is independent, so d(x, y) ∈ {3, 5}.
- **W lies in P.** Hence O ⊆ N(x) ∪ N(y), and every vertex of W lies in P \ X.
- **Sizes.** N[x] ∪ N[y] consists of the 2 crossings, the 6 O-vertices and the 4 picks (each crossing's F-neighbour and G-neighbour), so |W| = 20. Then |F_W| = 14 − 2 − 2 = 10 = |G_W|.
- **Component counts.**
  - Snake: P = e_1 —F— x —G— y —F— e_2. Deleting {x, f_x} and {y, f_y} from the two F-paths leaves k(F_W) <= 2. Deleting the two ends of the G-path [x, …, y] leaves one path.
  - Coil: k(F_W) = k(G_W) = 1.
  - In every case k(F_W) + k(G_W) <= 3. F_W and G_W are induced subgraphs of the induced forests F and G, so they are LFs.
- This contradicts Lemma 2.3. ∎

With S029/S030 (c = 0, 1 by hand), every case c <= 2 of the Q6 rung is now human.

### Proposition 2.5 (c = 3 hand reduction; proved by hand)
In the c = 3 snake case, use the configuration of S029 Lemma 4.4:
- K is the 3-cube on coordinates 1–3;
- X is three even corners of K;
- O^odd = K^odd;
- |O^even| = 3;
- the picks are x + e4 and x + e5.

Then:
- |F'^odd| = |G'^odd| = 6 and |F'^even| = |G'^even| = 5;
- every odd vertex of F (or of G) has own-half degree exactly 2;
- every crossing has exactly one F-pick and one G-pick, F-degree 1 and G-degree 1;
- each half has exactly one even non-crossing vertex of degree 1.

*Proof.*
- Let F (14 vertices, k_F = 2, so 12 edges) have a odd vertices. All of them are non-crossings, so |F'^even| = 11 − a.
- Counting F-edges from the odd side: 12 <= 2a. From the even side: 12 <= 3·1 + 2(11 − a). Hence a = 6, and the odd vertices have degree exactly 2.
- The odd neighbours of a crossing are its 3 K^odd neighbours (in O) and its 2 picks (odd, hence not in O, since O^odd = K^odd is full). If both picks were in one half, x would have degree 2 in that half. So there is one pick per half, and the even-side deficit of 1 sits at a non-crossing vertex. ∎

### Proposition 2.6 (c = 3 residual; computer-assisted, `q6_c3_residual.py`)
In the setting of Proposition 2.5, the W-vertices (19 of them: 6 odd and 13 even) admit:
- **F-side alone:** 1,174 labellings satisfying the degree-exactness of Proposition 2.5. Of these, 120 are induced LFs with k <= 2, and none has all three F-picks in one direction.
- **Both halves:** 792 labellings. Of these, 24 have both halves LFs with k <= 2, and **all 24 glue to a cycle plus a path**.

Hence c = 3 is impossible. Engine v2 confirms this independently (835 leaves, 0 survivors).

*Status:* a hand lemma plus a 792-labelling exhaustive check. **Not human.** A hand route would explain the glue failure. The natural guess is "both halves join the same pair of crossings by their inner path", but it is false: 96 of the 120 F-sides have a 7-vertex inner path joining a pair whose pick directions differ.

### 2.7 The c = 4 families, and why Lemma W does not reach them
For c = 3 and c = 4, W = Q5 \ (N[X] ∪ K^odd) (cube patterns) or Q5 \ N[X] ((2,2) placements) no longer obstructs on its own (`lemma_w.py`):
- **c = 3:** 4,632 (O^even, split) choices with k <= (2,2).
- **(4,0):** 5,622 with k <= (2,2), and 9,168 more with (3,2).
- **(2,2):** 4 crossing placements up to Aut(Q5), each with |W| = 12. The 6/6 splits with k_F <= 3, k_G <= 2 number 250, 92, 194 and 180.

So the pick constraints and the gluing are essential. Engine v2 (rules R1–R5) re-run (`q6_v2.py`), all with 0 survivors:

| case | configurations | leaves (v2) |
|---|---|---|
| snake c=2 | 36 | 386 |
| coil c=2 | 25 | 146 |
| snake c=3 | 2 | 835 |
| snake (4,0) | 3 | 498 |
| coil (4,0) | 3 | 148 |
| snake (3,1) | 174 | 622 |
| snake (2,2) | 1,326 | 1,689 |
| coil (2,2) | 694 | 851 |

Engine v2 is validated by `engine_control2.py`: in Q5, its SURVIVES leaves equal the real objects group by group, with 0 mismatches. See §6 for the logged figures.

### Theorem 2.8 (Q6 rung status)
s(6) <= 26 and c(6) <= 26.
- The cases c_min <= 2 are **human** (S029/S030 for c <= 1; Theorem 2.4 for c = 2).
- c = 3 is a **hand reduction plus a 792-labelling check** (Propositions 2.5–2.6).
- c = 4 is **computer-assisted at the Q5 level** (the S030 certificate, re-confirmed by engine v2).

The residual that resists a fully human proof is the c = 4 families: 174 + 1,326 + 694 configurations, plus 3 + 3 cube configurations. The pick-and-glue structure is not captured by the W-splits.

## 3. Q7 c = 1 (Task 3)

Setting: S is a 52-vertex snake of Q7 with c_b = 1, m = 6. The halves F and G are Q6 snakes sharing exactly the end x, with |F| + |G| = 52, so (|F|, |G|) ∈ {(26,26), (27,25), (25,27)}. Also |O| = 13, split 6/7 (S030 Proposition 5.1). Let ξ = type(x).

### Proposition 3.1 (c = 1 ledger; proved)
The four quantities e(F'_τ, O) and e(G'_τ, O) satisfy Lemma 2.2 for both τ and the two type-capacity equations. They then have exactly **one free parameter** a.

| (\|F\|,\|G\|) | ξ | D_ξ | D_{1−ξ} | e(F'_ξ,O), e(G'_ξ,O) | e(F_{1−ξ},O), e(G_{1−ξ},O) |
|---|---|---|---|---|---|
| (26,26) | 1−τ0 | −5 | +5 | a, 32 − e(O) − a | 37 − e(O) − a, a + 5 |
| (27,25) | τ0 | +5 | +3 | a, 38 − e(O) − a | 41 − e(O) − a, a − 5 |

In both cases e(F', O) − e(G', O) = 4(|F| − |G|), and e(F', O) + e(G', O) = 74 − 2e(O). With S030's chord count (64 + e(O)) and the budget (2, 0), **no contradiction follows from counting**, as S030 Theorem 2.10 predicts.

*Derivation.* O^τ receives edges only from type-(1−τ) vertices, so e(P^{1−τ}, O^τ) = 6|O^τ| − e(O).
- (26,26): x has type 1−τ0 and its 4 O-neighbours lie in O^{τ0} (6 vertices). So e(F'_ξ, O) + e(G'_ξ, O) = 36 − e(O) − 4, and e(F_{1−ξ}, O) + e(G_{1−ξ}, O) = 42 − e(O).
- (27,25): x has type τ0 and its 4 O-neighbours lie in O^{1−τ0} (7 vertices). So the two sums are 42 − e(O) − 4 = 38 − e(O) and 36 − e(O).

Then apply Lemma 2.2 with e_F(x) = e_G(x) = 1. For (26,26) this gives D_ξ = 6(26 − 1 − 26) + 1 = −5 and D_{1−ξ} = 6(26 − 1 − 24) − 1 = +5.

### Proposition 3.2 (rigidity collapse; proved, exact)
Let the free O-slots be |O| minus the O-vertices forced by the crossings' cost (m − 2 each):

| rung | m | \|O\| | forced | free |
|---|---|---|---|---|
| Q5 c = 1 (V = 14) | 4 | 3 | 2 | 1 (= w) |
| Q6 c = 2 (V = 28) | 5 | 6 | 6 | **0** |
| Q7 c = 1 (V = 52) | 6 | 13 | 4 | 9 |
| Q9 c = 1 (V = 193) | 8 | 64 | 6 | 58 |

At Q6, the W-structure (Lemma 2.3) is available precisely because the free count is 0. At Q7 c = 1, 9 free O-slots must be placed among the 57 vertices other than x, its 4 forced O-neighbours and its 2 P-neighbours, before any W-type rigidity appears. At Q9 c = 1, P has 192 vertices split 96/96, |O^τ| = 32 and the budget is (1, 1). The saturation rule then forces own-half degree 2 at every non-crossing P-vertex except two units of defect. But O is 25% of Q8 with 58 free slots, so the halves of the halves are nowhere near rigid.

S028 B4: a 192-edge Q9 snake with a coordinate used once needs d_8 <= 5, so d_8 >= 6 would exclude that class. d_8 is itself a statement about pairs of Q8 snakes sharing an end, so it is exactly the c = 1 pair problem one level up, and the 58 free O-slots show that the saturation rule gives no handle on it.

### 3.3 Owner approval request (not run)
**The computation:** a saturation tree for the Q7 c = 1 pair problem in Q6. Set x = 0. The labelling is:
- x's 4 O-neighbours, forced (one orbit);
- 9 free O-vertices (for (26,26): 2 more of type τ0 among 26, and 7 of type 1 − τ0 among 31);
- an F/G labelling of the remaining 49 vertices.

Prune with rules R1–R5 and the exactness of the budget (2, 0).

**Size estimate.**
- The raw O-placements number C(26,2)·C(31,7) ≈ 8.5·10^8 for (26,26), and C(26,3)·C(31,6) ≈ 1.9·10^9 for (27,25). (The type-τ pools exclude x, its 4 forced O-neighbours and its 2 P-neighbours.)
- The stabiliser of x and its two P-neighbours has order 48 (S4 on the 4 O-directions, times F↔G), leaving ≈ 10^7–10^8 orbits.
- The Q5 analogue (S030 `engine_control.py`) needs about one leaf per real object plus about 3 dead leaves per configuration.
- So the estimate is **at least 10^6 leaves and hours to days on one core** in the present Python engine.

**Recommendation:** do **not** approve this as stated. First develop the rigidity layer for Q6 halves (S032 task 2) so that the free-O count is cut by structure. The run was **not** performed.

### 3.4 Cases 2 <= c <= 7 at Q7
- No hand closure was achieved this session.
- By S030 Theorem 2.10, none closes by counting.
- By Proposition 3.2's method, the free O-slots number 12 + c − |N_O(X)|.
- A crossing has P-degree 2, or 1 if it is an end of P (at most two such), and no chords. So it has at most 4 O-neighbours, or 5 at an end. Hence |N_O(X)| <= 4c + 2.
- A free count of 0, which is what made Lemma W possible in Q6, therefore needs 12 + c <= 4c + 2, i.e. **c >= 4**, with almost disjoint crossing neighbourhoods.
- So W-type rigidity is unavailable in Q7 for c <= 3, and possible at best for 4 <= c <= 7. This is proved by the count above; whether it actually occurs is open, and is recorded for S032.

## 4. Q9 (Task 4)

### Lemma 4.1 (Huang-square lemma; proved)
Let A_n be Huang's signed adjacency matrix of Q_n (A_n² = nI, and every 4-cycle has negative sign product), and H ⊆ V(Q_n). Then:
- (A_n[H]²)_{uu} = deg_H(u);
- for d(u, w) = 2, the entry (A_n[H]²)_{uw} is ±1 if exactly one of the two common neighbours of u and w lies in H, and 0 otherwise;
- all other entries are 0.

*Proof.* (A_n[H]²)_{uw} = Σ_{v∈H} A_{uv}A_{vw}. For d(u, w) = 2 the two common neighbours v, v' contribute A_{uv}A_{vw} and A_{uv'}A_{v'w}. The 4-cycle u v w v' has sign product −1, so these two terms have opposite signs. They cancel when both v, v' ∈ H, and give ±1 when exactly one is. ∎

### Theorem 4.2 (Huang-square criterion; proved)
Let Γ_H be the graph on H joining u and w when d(u, w) = 2 and exactly one common neighbour lies in H ("open pairs"), and D_H the degree matrix. Then:
- λ_max(A_n[H])² <= ρ(D_H + A(Γ_H)) <= ρ(A_H)²;
- if |H| > 2^(n−1), then ρ(D_H + A(Γ_H)) >= n.

*Proof.*
- λ_max² is an eigenvalue of A_n[H]², and ρ(B) <= ρ(|B|) entrywise. By Lemma 4.1, |A_n[H]²| = D_H + A(Γ_H).
- Also D_H + A(Γ_H) <= A_H² entrywise, because an open pair has exactly one common neighbour in H, so (A_H²)_{uw} = 1 >= 1. Perron–Frobenius monotonicity gives the second inequality.
- If |H| > 2^(n−1), interlacing (S030 Lemma 6.3) gives λ_max(A_n[H]) >= √n. ∎

**Corollary 4.3.**
1. The criterion is **at least as strong as ρ(A_H) >= √n**, and strictly stronger whenever H has induced 4-cycles. A closed pair contributes 2 to A_H² and 0 here.
2. **S030 Corollary 6.4 follows.** If Δ(S ∪ A) <= 3 with no cubic component, then ρ(D + A_Γ) <= ρ(A_H)² < 9.
3. **The Laplante–Naserasr–Sunny bound follows.** Since ρ(A_H)² <= max_{uv∈E(H)} deg(u)deg(v) (a classical bound), every (2^(n−1)+1)-set has an edge with deg(u)deg(v) >= n.
4. **Certificates.** Any positive vector w with ((D + A_Γ)w)_u < n·w_u for all u certifies ρ < n (weighted Gershgorin). This is the natural interface with S009-style local weights.

### Proposition 4.4 (a snake's own rows; proved)
For a snake (induced path) S, Γ_S consists exactly of the pairs at path-distance 2. So every row of D_S + A(Γ_S) has sum <= 4, and ρ <= 4.

*Proof.* Let w ∈ S with d(u, w) = 2, and let the common neighbour be v ∈ S. Then v is a path-neighbour of u, and w is a path-neighbour of v. The other common neighbour is not in S, since S is induced. ∎

### Proposition 4.5 (sparse pendant augmentation; proved)
Let S be a snake of Q_n, n >= 6. Let A be a set of exterior vertices such that:
- (i) each a ∈ A has exactly one S-neighbour s(a), interior to S;
- (ii) d(a, a') >= 3 for a ≠ a';
- (iii) the attachment points s(a) are pairwise at path-distance >= 3.

Then every row sum of D + A_Γ on S ∪ A is at most 5. Hence |S| + |A| <= 2^(n−1).

*Proof.* Row(a) = 1 + 2 (open pairs with s(a)±). For u = s(a), the row is 3 + 2 (u±±). For a path-neighbour u± of u, the row is 2 + 3 (u∓ via u, a, and the next path vertex). Every other row is <= 4.

Each "open" claim holds because the fourth vertex of the relevant square is adjacent to a, or to two path vertices, and so lies outside H: otherwise (i), (ii) or the inducedness of S fails. Apply Theorem 4.2 with 5 < n. ∎

Red-team (`huang_square.py`): greedy families on the Q6 and Q7 objects have maximum row sum exactly 5.

### Theorem 4.6 (what is proved about 192-edge Q9 snakes)
Let S be a 193-vertex snake of Q9. Then:
- (a) the necessary conditions of S030 Proposition 6.1;
- (b) **no** exterior set A with |A| >= 64 has ρ(D + A_Γ)[S ∪ A] < 9. In particular, no such A has all row sums <= 8, or a weighted certificate as in Corollary 4.3(4);
- (c) S has at most 63 exterior vertices in any family satisfying (i)–(iii) of Proposition 4.5;
- (d) at every coordinate with c_b = 1: P has 192 vertices split 96/96, |O^τ| = 32, the budget is (1, 1), and 58 O-slots are free (Proposition 3.2).

So **s(9) <= 191 would follow from any lemma producing, in every 193-snake, 64 exterior vertices whose addition keeps ρ(D + A_Γ) below 9.**

### Proposition 4.7 (the barrier, quantified; proved)
In a 193-vertex snake of Q9:
- the 319 exterior vertices receive Σ deg_S = 9·193 − 2·192 = 1,353 incidences;
- since n_{>=5} <= ⌊1353/5⌋ = 270, at least 49 exterior vertices have S-degree <= 4;
- nothing forces any exterior vertex of S-degree <= 3, let alone a pendant one.

In the calibration objects, adding one exterior vertex of S-degree s alone gives a maximum row sum of 5 (s = 1), 4–6 (s = 2), 6–9 (s = 3) and 7–10 (s = 4) (logged). So S-degree-4 vertices are borderline against the Gershgorin threshold 8 at Q9. Counting therefore cannot supply the 64 vertices, and S009's exterior profiles would have to. The coupling was not attempted this session: S009's admissible profiles constrain the exterior of near-extremal snakes, and turning them into a lower bound on low-load exterior vertices is the S032 task.

### 4.8 Calibration (Task 4(c))

| object (in-session) | \|S\| | Huang slack | max augmentation keeping ρ(D + A_Γ) < n |
|---|---|---|---|
| Q5 (14,1), 4 orbits | 14 | 2 | **2** (exact, exhaustive up to t = 3) |
| Q5 (14,2), 24 orbits | 14 | 2 | **2** |
| Q5 (15,3), 1 orbit | 15 | 1 | **1** |
| Q5 (13,1), 24 orbits | 13 | 3 | **3** |
| Q6 snake (14-snake ⊕ 12-segment of a Q5 snake) | 26 | 6 | >= 6 (greedy) = slack |
| Q7 snake (Q6 object ⊕ 8-segment of its coordinate permutation) | 34 | 30 | >= 29 (greedy) |

Notes:
- The Q5 values are decided exactly: 5I − M positive definite, by fraction-free elimination.
- The signed criterion (floating point) gave the same values as the combinatorial one on every Q5 class.

**Reading.**
- On every existing object tested, the criterion reaches exactly Huang's slack (Q5, exhaustive) or at least comes close (greedy). So it does not waste capacity.
- In Q5, the analogue of the needed lemma, "every snake augments by >= 2", is **true** on all existing snakes. This is consistent with the route, but not evidence for a proof.
- A side observation: no 27-vertex Q6 snake has a coordinate with c = 1. The scan takes F a 14-snake orbit representative and G any initial segment of a listed 13- or 14-snake from an end x of F; the maximum of |F| + |G| is 26. This reproduces S027/S028's d_5 = 2.

## 5. Prior art and listings

**Listings**, refreshed 19 December 2026:
- Leaps in Bounds: 191 (Orland et al., arXiv 2607.15270, dated 2026-07-16) to 247 (Lean, pinetail-a, 2026-12-10). No entry after 10 December.
- minortriad: n = 9, snake 191, coil 192, symmetric coil 186; no update date shown.

**Searches** (this session; standard web search):
- No computer-free proof of s(6) = 26 was found. The known route is exhaustive search (Östergård–Pettersson 2015).
- Adelson–Alter–Curtz 1973 (Congr. Numer. 8, 111–124) was found only as a citation, not the text. Kautz 1958 and Davies 1965 remain **not read**.
- The S029/S030 novelty statements therefore stand unchanged. Theorem 1.3 and Lemma 2.3 use only standard ingredients (projection, degree counting, R(3,3) on K5, the Desargues graph). We claim them as new proofs of known values, not new values, and **not** as established first discoveries.
- **Huang-square refinement:** a targeted search found no statement of Theorem 4.2. The squaring step is the core of Huang's proof, and the observation |A_n[H]²| = D + A(Γ_H) is natural, so it may be folklore. Not claimed as novel.
- Relation to Laplante–Naserasr–Sunny (MFCS 2020): Corollary 4.3(3).

## 6. Red-team, corrections and pivots

- **Correction (in-session, mathematics).**
  - *What went wrong.* During the d = 3 analysis an arc split (1, 5) of C^10 was briefly claimed to give m_col + ε = 3 ≠ 4.
  - *Correction.* On recomputation it gives 4, so the claim was withdrawn. The written proof (steps 1–5) does not use it.
- **Correction (in-session, wording).**
  - *What went wrong.* The first docstring of `lemma_w.py` called the c = 2 crossings "same type".
  - *Correction.* They have opposite types: two vertices have at most two common neighbours, and each needs 3 O-neighbours in a 3-slot class. Fixed before commit. The lemma and its checks were unaffected (they use d ∈ {3, 5}).
- **Refuted hypothesis (c = 3).** "The inner path of each half joins the two crossings with equal pick direction." This was tested in-session and is false for 96 of 120 F-sides (§2, Proposition 2.6).
- **Negative results recorded.**
  - Lemma W alone does not close c = 3, (4,0) or (2,2) (§2.7).
  - The interval form of Lemma 2.2 barely prunes.
  - Every 26-edge Q6 snake has c_b >= 2 in every coordinate (by the side observation in §4.8).
- **No circularity.**
  - No step uses s(6) = 26, s(7) = 50 or c(n) values that it is meant to prove.
  - Theorem 2.4 uses Λ5(1) = Λ5(2) = 14 (S030 Theorem 3.1, by hand) and S029's c <= 1 reductions.
  - The Q6/Q7 calibration objects are built from the Q5 lists and verified directly. Calibration is evidence only.
- **Independent validation.**
  - Every computer-assisted lemma (1.1, 1.2, 2.6) is cross-checked by a script independent of the engine, using brute force over explicit labellings.
  - Engine v2 is validated by `engine_control2.py` against the S029 lists (projection along coordinate 5). In every group, real objects = SURVIVES leaves, with 0 mismatches (`logs/engine_control2.log`):

    | (V, k) | real objects | groups |
    |---|---|---|
    | (14,1) | 15,360 | 8,064 |
    | (13,1) | 84,480 | 57,408 |
    | (14,2) | 57,984 | 35,088 |
    | (15,3) | 1,536 | 1,152 |

    Rule R5 fired 541,028 times during the control without refuting any real object.

## 7. Verification inventory (`research/verification/s031/`)

`run_all.sh` rebuilds every log deterministically on one core (a full run took 18 min 38 s, almost all of it `engine_control2.py`). `logs/SHA256SUMS` lists the checksums. Every computation is one of:
- in Q3–Q5;
- on Q4/Q5 half-cube configurations;
- the verification of explicit objects in Q6/Q7 built from Q5 lists.

| script | lemma | log |
|---|---|---|
| `q5_structure.py` (+ S029 `lf_count.c`) | Prop 1.1, Lemma 1.2, Theorem 1.3 check, c = 2 letter classes | `q5_structure.log` |
| `balance_check.py` | Lemma 2.2 red-team (Q3, Q4, Q5) | `balance_check.log` |
| `lemma_w.py` | Lemma 2.3 (structure and brute force); §2.7 W-tests | `lemma_w.log` |
| `q6_c3_residual.py` | Propositions 2.5–2.6 | `q6_c3_residual.log` |
| `satengine2.py`, `q6_v2.py`, `q6_c2_endpoint.py` | engine v2 (R5 = Lemma 2.2) reruns of the S030 families | `q6_v2_tree.txt`, `q6_c2_endpoint.log` |
| `engine_control2.py` | engine v2 soundness/completeness in Q5 | `engine_control2.log` |
| `huang_square.py` | Lemma 4.1 (entry formula, all subsets of Q3/Q4), Theorem 4.2 chain, Q5 exact calibration, Q6/Q7 objects, Proposition 4.5 red-team | `huang_square.log` |
| `s031lib.py` | shared helpers (imports `../s030/s030lib.py`) | — |

There is no snake or coil search in any cube, no SAT/ILP, and no stochastic search. The Q6/Q7 objects are built by composing verified lower-dimensional snakes along a shared end vertex. That uses a bounded scan over the Q5 lists or the coordinate permutations, which is construction plus verification, not search in the target cube.

## 8. Status labels

**Proved by hand:**
- Theorem 1.3, Corollary 1.4 (modulo Lemma 1.2);
- Lemmas 2.1, 2.2, 2.3;
- Theorem 2.4;
- Proposition 2.5;
- Propositions 3.1, 3.2;
- Lemma 4.1, Theorem 4.2, Corollary 4.3;
- Propositions 4.4, 4.5, 4.7;
- Theorem 4.6 (necessary conditions).

**Computer-assisted (Q5 level), each validated by independent brute force:**
- Proposition 1.1, Lemma 1.2;
- Proposition 2.6;
- the c = 4 cases of Theorem 2.8 (S030 certificate, engine v2).

**Computational evidence only:**
- the Q6/Q7 calibration (greedy);
- the single-addition load data;
- the side observation that 27-vertex Q6 snakes have no c = 1 coordinate.

**Not achieved:**
- a fully human Q6 (the residual is c = 4, and c = 3's 24-labelling check);
- the Q7 c = 1 case;
- any Q9 exclusion.

**Open:**
- a hand proof of Lemma 1.2;
- a structural explanation of the c = 3 glue failure;
- an exterior-packing lemma for Theorem 4.6;
- the S009 coupling.

## 9. Next

The full prompt is in `NEXT.md` (S032). Its principal outcomes:
- finish the human Q6: hand proofs of Lemma 1.2, the c = 3 glue failure and the c = 4 families, via W plus pick structure;
- a rigidity layer for Q6 halves that cuts Q7 c = 1's free O-slots;
- an exterior-packing lemma (S009 profiles → low-load exterior vertices) for Theorem 4.6.
