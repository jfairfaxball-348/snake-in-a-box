# S029 — Operation Calibration Ladder (18 December 2026)

Branch `claude/gifted-galileo-2s2mk6`, started from `0234178` (S028; parent `a53d753` = S027). Exact-value workstream, under the owner's S028 instruction:
- mathematics first;
- computation limited to dimensions below the target cube or bounded local configurations;
- no snake or coil search in the target cube.

`main`, `formal/`, `LICENSE`, the frozen S009 <=240 proof, its metadata and the Palomar package are untouched. Edge convention throughout: a snake's length is its number of edges; a coil's length is its number of edges, which equals its number of vertices.

## 0. Outcome

| Result | Status |
|---|---|
| s(5) <= 13, i.e. no 14-edge snake in Q5 (Theorem 3.1) | **Proved by hand.** Uses only Huang's spectral bound in Q4 and a 10-row table that can be checked by inspection. |
| c(5) <= 14 (Theorem 3.2) | **Proved by hand**, in three lines. |
| s(6) <= 26 and c(6) <= 26 (Theorem 4.1) | **Proved, computer-assisted at the Q5 level.** See below. |
| Q7 rung (no 51-edge snake) | **Not achieved.** The barrier is quantified (§7). |
| Q9 analogue at 192 edges | **Stated and attempted** (§6.2). It yields necessary conditions only, with no contradiction at any crossing count. The exact barrier is the slack ratio. |

How Theorem 4.1 is proved:
- **By hand:** the cases c = 0 and c = 1, the reduction of the remaining cases to extremal halves, and every parity, type and 3-cube lemma.
- **Computer-assisted (Q5 level):**
  - Lemma 4.2: the exact values Λ5(1..3) and the classification of the extremal halves. Two independent methods agree, plus a Burnside orbit count.
  - Lemma 4.6: a 463-configuration case-tree certificate. Every step in it is a named deduction rule.
- **Q6 enumeration:** none.
- **c = 2 case:** it also has a fully human certificate (§4.4), given the four Q5 snake classes.

The repository bound is unchanged: 191 <= s(9) <= 240. Both listings were refreshed on 18 December 2026:
- Leaps in Bounds lists 191 (Orland et al., arXiv 2607.15270, via Tom Ace's records) and 247 (Lean certificate, 2026-12-10).
- Tom Ace's minortriad page lists, for n = 9, snake 191 and coil 192, with no update date.

No new record is claimed.

**Main strategic finding.** The ladder argument works in Q5 and Q6 because both are at capacity:
- the slack σ = 2^(n−1) − (L+1) is at most n − 2;
- the halves are forced to be exactly extremal.

At the 192-edge target in Q9, σ = 63 against a demand of n − 3 = 6 per crossing, and the half-capacity margin is already +5 at one crossing. So the method as constituted cannot reach s(9) <= 191. This is barrier B5 (§6.3), and it refines S028 B1 and B4.

## 1. Prior art (task 1)

No computer-free proof of s(5), c(5), s(6), c(6) or s(7) was found. What the literature says:
- **Allison–Paulusma (arXiv 1603.05119):**
  - n <= 5: "Kautz determined a longest coil" (Kautz, IRE Trans. EC‑7 (1958) 179–180); the method is not specified.
  - Davies (IEEE Trans. EC‑14 (1965) 261) used exhaustive search for snakes with n <= 6 and the coil with n = 6.
  - n = 7: Potter et al. used a genetic algorithm for the snake, and Kochut (1996) an exhaustive search for the coil.
  - n = 8: Östergård–Pettersson used canonical augmentation: s(8) = 98 (Graphs Combin. 31 (2015) 1019–1028) and c(8) = 96 (DAM 179 (2014) 193–200).
- **Orland et al. (arXiv 2607.15270):**
  - "Exhaustive search established the snake optima through Q8."
  - Appendix D gives the snakepit (induced linear forest) maxima Λ(n) = 1, 2, 4, 7, 13, 26, 52 edges with k_min = 1, 1, 1, 1, 1, 1, 4. The Q7 value is CP-SAT computer-assisted.
  - It states L(n,k) + k <= 2^(n−1). This is our Lemma 2.2 in edge form, so **Lemma 2.2 is prior art**.
- **OEIS A000937:** a(7) is credited to Kochut's exhaustive search, a(8) to Paterson–Tuliani 1998.
- **Other sources seen:**
  - Emelyanov–Lukito (DM 218 (2000)) is asymptotic.
  - Adelson–Alter–Curtz 1973 (Congr. Numer. 8, "characterization of maximal snakes") was **not accessed**.
  - The WVU thesis pages returned HTTP 503 and were not retried.
- **General upper-bound literature** (Danzer–Klee 1967, Douglas 1969, Solov'eva 1987, Abbott–Katchalski 1988/1991, Snevily 1994, Zémor 1997, Hashimoto 2026) is asymptotic or dual-certificate based. It was not evaluated at n <= 8.

**Novelty statement.** We know of no published computer-free proof of s(5) <= 13 or s(6) <= 26. Before calling either proof new, the following must be read: Adelson–Alter–Curtz 1973, Kautz 1958, the Davies 1965 method, and the thesis literature. The ingredients are standard: the projection decomposition, double counting, and Huang's matrix. What may be new is the combination: type and capacity counting, the 3-cube rigidity lemma, and the Q5-level certificate.

## 2. Notation and dimension-free lemmas

**Notation.**
- Q_n has vertex set {0,1}^n. The parity (type) of a vertex is its weight mod 2.
- A *snake* is an induced path S = v_0 … v_L; s(n) is its maximum length L.
- A *coil* is an induced cycle; c(n) is its maximum length.
- A *linear forest* (LF) here always means an induced subgraph of Q_n whose components are paths. Λ_n(k) is the maximum number of vertices of an LF with exactly k components, so Λ_n(1) = s(n) + 1.
- c_b is the number of edges of S in coordinate (direction) b, so Σ_b c_b = L.

**Lemma 2.1 (projection and halves; S027 T1).** Let S be a snake in Q_n, b a coordinate with c = c_b >= 1, and π the map deleting coordinate b. Define F = π(S ∩ {x_b=0}) and G = π(S ∩ {x_b=1}). Then:

(a) F and G are LFs of Q_{n−1} with F ∩ G = X, where X is the set of c *crossing points* (the images of the b-edges). Also |F| + |G| = L + 1. The b-edges cut S into c+1 segments, which alternate between the two layers; each segment is one component, so k_F + k_G = c + 1. Every crossing point has degree <= 1 in F and in G.

(b) P := F ∪ G is a simple path p_0 … p_{L−c} of Q_{n−1}: the projected walk with each b-edge contracted. No two crossing points are adjacent.

(c) Every Q_{n−1}-neighbour of a crossing point that lies in P is a P-neighbour of it.

For a coil, P is a simple cycle with L − c vertices, k_F + k_G = c, and c is even.

*Proof.* Most of this is S027 T1. The points needed here:
- v ∈ F ∩ G puts both v×0 and v×1 on S; they are adjacent in Q_n, so (S is induced) they are consecutive on S.
- Two segments in one layer that are adjacent or share a vertex would create a chord of S.
- If crossing points x and x' were adjacent, the four vertices x×{0,1} and x'×{0,1} would induce a 4-cycle inside S.
- For (c): if u ∈ F and u ~ x, then u×0 ~ x×0 on S, so they are consecutive. ∎

**Lemma 2.2 (Huang–LF bound; prior art, Orland et al. App. D).** For n >= 4, every LF of Q_n has at most 2^(n−1) vertices.

*Proof.* Huang's signed adjacency matrix A_n satisfies A_n² = nI. So any induced subgraph H with |H| > 2^(n−1) has λ_max(A_n[H]) >= √n >= 2, by Cauchy interlacing. On the other hand |λ(A_n[H])| <= ρ(H), and for a linear forest ρ(H) < 2, because a path on k vertices has ρ = 2cos(π/(k+1)). ∎

Q3 shows that n >= 4 is needed: it has a 5-vertex snake. Acyclicity is essential, because cycles have ρ = 2; this is where S028 B2 enters.

**Lemma 2.3 (crossing cost and capacity).** Let O = Q_{n−1} \ P and O^τ = O ∩ {parity τ}.
- An interior crossing point x has exactly n − 3 neighbours in O. A crossing point that is an end of P has n − 2.
- All of these neighbours have the parity opposite to x.
- P alternates parity, so |O^τ| = 2^(n−2) − |P^τ|, where |P^τ| = ⌈|P|/2⌉ for the type of p_0.

The slack is σ = 2^(n−1) − (L+1), and |O| = σ + c.

*Proof.* x has n − 1 neighbours, of which 2 (or 1) are P-neighbours; by Lemma 2.1(c) the rest lie outside P. ∎

**Lemma 2.4 (position parity).** Let segment j have s_j vertices, so Σ s_j = L + 1. Crossing i sits at P-position d_i = s_0 + … + s_{i−1} − i. Hence type(x_i) = type(p_0) + d_i (mod 2) and d_{i+1} − d_i = s_i − 1. Write t_i = d_i mod 2. Then:
- c = 1: t_1 ≡ s_0 − 1.
- c = 2: t_1 + t_2 ≡ s_1 − 1. The two crossings have opposite types iff the middle segment has an even number of vertices.
- c = 3: t_1 + t_2 + t_3 ≡ s_0 + s_2 = |F|.
- c = 4: t_1 + … + t_4 ≡ s_1 + s_3 = |G|.

The same holds for coils, with cyclic positions.

**Lemma 2.5 (common neighbours).**

(a) Two distinct vertices of equal parity have 0 or 2 common neighbours.

(b) Let U be a set of 4 vertices of one parity, and Y a set of vertices of the other parity each adjacent to at least 3 vertices of U. If |Y| >= 3, then U is the parity class of a 3-dimensional subcube K, Y lies in the other class of K, and |Y| <= 4. In every other case |Y| <= 2.

*Proof of (b).* Take y_1 = 0 with neighbours e_a, e_b, e_c in U. By (a), y_2 shares exactly two of them, so y_2 = e_a + e_b, and the fourth element u_4 of U is adjacent to y_2 but not to 0, so u_4 = e_a + e_b + e_d. A third vertex y_3 must be e_a + e_c or e_b + e_c and adjacent to u_4, which forces d = c. So U = {e_a, e_b, e_c, e_a+e_b+e_c}, and every candidate y is an even vertex of K = ⟨a,b,c⟩. ∎

Checked exhaustively for n = 4, 5, 6 (log D). The counts of 4-sets are exactly: the 3-cube classes give 4 vertices; all other 4-sets give at most 2.

**Lemma 2.6 (word facts; standard).** In a snake word:
- Every factor of length >= 2 has at least two letters occurring an odd number of times. Consequently equal letters are at least 3 apart, and c_b <= ⌊(L+2)/3⌋.
- Every factor of length s(n−1) + 1 contains all n letters.

In Q6 at L = 27: c_b <= 9 and every 14-letter factor uses all 6 letters. These facts are necessary conditions only; they were not needed for the contradictions below.

## 3. Q5 rung (task 2)

### Theorem 3.1. s(5) <= 13

Suppose S is a 14-edge snake in Q5. Since Σ c_b = 14 over 5 coordinates, choose b with c := c_b <= 2.

- **c = 0.** S lies in a Q4 facet and has 15 > 8 vertices, contradicting Lemma 2.2.
- **c = 1.** |P| = 14, which splits 7/7, and |O| = 2, which splits 1/1. The crossing needs 2 opposite-type O-neighbours (3 if it is an end of P), but only 1 is available.
- **c = 2.** |P| = 13: P has 7 vertices of the type α of p_0 (even positions) and 6 of the type β, so |O^α| = 1 and |O^β| = 2.
  - A β-crossing would need 2 neighbours in O^α, which has 1 vertex; an end-of-P crossing would need 3.
  - So both crossings x and y are interior α-vertices, each adjacent to both vertices o, o' of O^β.
  - Then x, o, y, o' is a square. Fix coordinates (ij|kl) with x = 00|00, y = 11|00, o = 10|00 and o' = 01|00.
  - Name the other vertices:
    - a1 = 00|10, a2 = 00|01;
    - b1 = 11|10, b2 = 11|01;
    - e1 = 10|10, e2 = 10|01, e3 = 01|10, e4 = 01|01;
    - e5 = 00|11, e6 = 11|11;
    - f1 = 10|11, f2 = 01|11.
  - The even vertices are x, y and e1…e6. O = {o, o', o_α} with o_α ∈ {e1,…,e6}.

  The segments are F = A ∪ C (the two end segments) and G (the middle segment, a path from x to y).
  - x and y have the same type, so |G| is odd. By Lemma 2.2 in Q4, |F| <= 8 and |G| <= 8.
  - Since |F| + |G| = 15, this gives |G| = 7 and |F| = 8.
  - G = x–a–m–f–m'–b–y with a ∈ {a1,a2}, b ∈ {b1,b2}, f ∈ {f1,f2} and m, m' even. A middle odd vertex equal to another a or b would make a chord of the induced LF G.
  - The symmetry k↔l fixes x, y, o, o' and swaps a1↔a2, so assume a = a2. There are exactly 10 such G (log F lists all 20 induced 7-vertex x–y paths avoiding o and o'; 10 pass through a2).

  *Counting identity.* Let G' = G \ {x,y}. Every vertex of P \ X has 4 neighbours in Q4: its P-neighbours, its O-neighbours, and its chords to the other half (Lemma 2.1(c): crossings have no chords).
  - Summing over P \ X: 44 − 20 = e(P\X, O) + 2·ch.
  - Counting at O: e(P\X, O) = (12 − 2e(O)) − 4.
  - Hence ch = 8 + e(O).
  - Counting the same chords from G' (each G' vertex has 2 path-neighbours): ch = 10 − e(G', O).
  - Therefore e(G', O) = 2 − e(O), which is equivalent to

     #(G ∩ {e5,e6}) = e(G', o_α) + [o_α ∈ {e1,…,e4}].   (★)

  - The right-hand side is always >= 1: e1…e4 contribute the bracket, e5 is adjacent to a2 ∈ G', and e6 is adjacent to b ∈ G'.

  *Table (log F).* For each of the 10 paths and each admissible o_α, either (★) fails or F = Q4 \ (O ∪ G') has a vertex of degree 3:

  | G | o_α, verdict |
  |---|---|
  | x‑a2‑e2‑f1‑e1‑b1‑y | e3, e4, e5, e6: (★) has left side 0 |
  | x‑a2‑e2‑f1‑e6‑b1‑y | e1: 1≠3; e3, e4, e5: 1≠2 |
  | x‑a2‑e4‑f2‑e3‑b1‑y | e1, e2, e5, e6: left side 0 |
  | x‑a2‑e4‑f2‑e6‑b1‑y | e1, e2, e5: 1≠2; e3: 1≠3 |
  | x‑a2‑e5‑f1‑e1‑b1‑y | e2: 1≠3; e3, e4, e6: 1≠2 |
  | x‑a2‑e5‑f1‑e6‑b1‑y | e1, e2: 2≠3; e3: deg 3 at b2; e4: deg 3 at a1 |
  | x‑a2‑e5‑f1‑e6‑b2‑y | e1: deg 3 at e3; e2: 2≠4; e3: 2≠1; e4: 2≠3 |
  | x‑a2‑e5‑f2‑e3‑b1‑y | e1, e2, e6: 1≠2; e4: 1≠3 |
  | x‑a2‑e5‑f2‑e6‑b1‑y | e1: deg 3 at b2; e2: deg 3 at a1; e3, e4: 2≠3 |
  | x‑a2‑e5‑f2‑e6‑b2‑y | e1: 2≠1; e2: 2≠3; e3: deg 3 at e1; e4: 2≠4 |

  Every row is contradictory. ∎

### Theorem 3.2. c(5) <= 14

*First proof.* A coil with >= 16 vertices, minus one vertex, is an induced path with >= 15 vertices, contradicting Theorem 3.1. Coil lengths are even, so c(5) <= 14.

*Direct proof.* In a 16-coil the counts c_b are even and sum to 16, so some c_b ∈ {0, 2}.
- c_b = 0: Lemma 2.2 (16 > 8).
- c_b = 2: P is a closed path on 14 vertices (7/7), so |O| = 2 (1/1), and a crossing needs 2 opposite-type O-neighbours. Contradiction. ∎

### 3.3 Where acyclicity, connectivity and endpoints enter (B2, B3), and tightness

- **Acyclicity (B2)** enters only through Lemma 2.2 in Q4, the bound 8 for the halves. That bound uses ρ < 2, which fails for 2-regular sets: the induced 8-cycles of Q4 meet the bound 2^(n−1) with equality.
- **Connectivity** enters through k_F + k_G = c + 1 (the halves are the segments of one path) and through the parity of |G| (G is a single x–y path).
- **Endpoints (B3)** enter in four places:
  - the target L = 14 against the coil 16;
  - the possibility of odd c (c = 1);
  - end-of-P crossings, which cost n − 2 instead of n − 3;
  - the 7/6 type imbalance of an odd |P|.
- **Tightness on the 14-coil.** The real 14-coil has c_min = 2, |P| = 12 and |O| = 4 (2/2). Each crossing needs exactly 2 opposite-type O-neighbours, so capacity is met with equality. No argument built from these counts alone can exclude it, consistent with c(5) = 14.

Brute-force re-confirmation (log A): s(5) = 13 and c(5) = 14. This is re-confirmation only.

## 4. Q6 rung (task 3)

### Theorem 4.1. s(6) <= 26 and c(6) <= 26

*Status: proved; computer-assisted at the Q5 level (Lemmas 4.2 and 4.6); no Q6 enumeration.*

**4.1 Reduction (by hand).**
- It suffices to exclude 27-edge snakes and 28-coils: a longer snake contains a 27-edge subsnake, and a coil of length >= 30 contains an induced path with 29 vertices.
- Since 27 < 30 and 28 < 30, some coordinate has c_b <= 4; any such coordinate works, and minimality is not needed. For coils c_b is even.
- **c = 0:** Lemma 2.2, since 28 > 16.
- **c = 1 (snakes only):** Theorem 3.1 gives Λ5(1) = 14, so |F| = |G| = 14 and the crossing sits at position d_1 = 13, which is odd.
  - P has 27 vertices: 14 of type(p_0) and 13 of the other type.
  - The crossing has the minority type, so it needs 3 O-neighbours of type(p_0), but |O^{type p_0}| = 16 − 14 = 2. Contradiction.
  - This also gives a human proof of S028's d_5 >= 1, which is the input needed here.
- **Component counts.** Each half has at least ⌈c/2⌉ components, since every component carries at most 2 crossing points.

**Lemma 4.2 (computer-assisted, Q5).**

(a) Λ5(1) = 14, Λ5(2) = 14 and Λ5(3) = 15. The full table is in `logs/lf_count_q5.log`, with 64,233,113 LFs in Q5. Two independent methods give identical tables:
- a direct DFS over vertex inclusion (`lf_count.c`);
- all 14,911² pairs of Q4 LFs tested directly in Q5 (`lf_layers.c`).

(b) Under Aut(Q5), the extremal LFs fall into orbits as follows; the counts are by orbit marking and by Burnside's lemma (`burnside.c`):

| (V, k) | sets | orbits |
|---|---|---|
| (14, 1) | 15,360 | 4 |
| (14, 2) | 63,360 | 24 |
| (15, 3) | 1,920 | 1 |

All 14-vertex Q5 snakes have letter counts (1,2,3,3,4) (log E).

Lemma 4.2(a) with the component counts forces the halves to be:

| Case | Halves |
|---|---|
| snake, c = 2 | (14-path, 2-component 14) |
| coil, c = 2 | (14-path, 14-path) |
| c = 3 | (2-comp 14, 2-comp 14) |
| snake, c = 4 | (2-comp 14, 3-comp 14) or (2-comp 13, 3-comp 15) |
| coil, c = 4 | (2-comp 14, 2-comp 14) |

In every case one half H is extremal, so up to Aut(Q5) (which extends to Q6 fixing b) it is an orbit representative from Lemma 4.2(b).

**4.2 Type lemmas (by hand, from Lemmas 2.3–2.5).**

- **Lemma 4.3 (c = 2).** |P| = 26, which splits 13/13, so |O^τ| = 3 for each type.
  - The middle segment is a 14-vertex path, so x and y have opposite types (Lemma 2.4).
  - No crossing is an end of P: that would need 4 neighbours in a 3-set.
  - So each crossing has exactly 3 O-neighbours, and they fill O^{opposite}.
  - Hence O = N_O(x) ∪ N_O(y) is determined by the two Hb-neighbours ("picks") of the crossings.

- **Lemma 4.4 (c = 3).** |P| = 25, so |O^{τ0}| = 3 and |O^{1−τ0}| = 4, where τ0 = type(p_0).
  - A crossing of type 1−τ0 needs all of O^{τ0}. Two such crossings would share 3 neighbours, contradicting Lemma 2.5(a).
  - By Lemma 2.4 (|F| = 14) the number of crossings of type 1−τ0 is even, hence 0.
  - So all three crossings have type τ0, and each has 3 neighbours in the 4-set O^{1−τ0}.
  - By Lemma 2.5(b), O^{1−τ0} is the opposite class K^{1−τ0} of a 3-subcube K, and the crossings are three of the four τ0-vertices of K.
  - Each crossing's two P-neighbours lie in the two non-K directions. One is its neighbour in H; the other is forced to be its neighbour in Hb.
  - No crossing is an end of P: its fourth O-neighbour would lie outside K, but O^{1−τ0} = K^{1−τ0}.
  - (In-session correction: an earlier exploration step claimed three same-type crossings cannot share a 4-set; see CORRECTIONS.)

- **Lemma 4.5 (c = 4).** |P| = 24 (12/12), so |O^τ| = 4 for each type.
  - By Lemma 2.4 the crossing type pattern (#even, #odd) is (4,0), (2,2) or (0,4) if |G| = 14 (snake (14,14) case and all coils), and (3,1) or (1,3) if |G| = 13.
  - Two crossings of the same type have exactly 2 common neighbours, and both lie in O (3 + 3 − 4 = 2).
  - Three or four crossings of one type form the 3-cube configuration of Lemma 4.4.
  - A crossing that is an end of P needs all of O^{opp}, so no other crossing has its type.

**Lemma 4.6 (computer-assisted certificate, Q5 level; `q6_certificate.py`, full tree in `logs/q6_certificate.txt`).** For each case:
1. H runs over the orbit representatives.
2. X runs over the c-subsets of H's component ends that satisfy Lemmas 4.3–4.5.
3. The picks run over the free neighbours that those lemmas allow.

Every resulting configuration is refuted by four deduction rules, each a one-line consequence of the definitions:
- **D0:** non-pick free neighbours of crossings lie in O (Lemma 2.3).
- **D1:** if O^τ has reached its capacity, every other τ-vertex outside H lies in Hb.
- **D2:** a vertex with >= 3 neighbours in Hb lies in O.
- **D3:** if exactly m − |X| candidates remain, all of them lie in Hb.

When these rules stall, the tree branches on one vertex (in Hb or in O). The contradictions reached are:
- a vertex forced into both Hb and O;
- O^τ overflow;
- forced Hb not a linear forest;
- a crossing gaining a second Hb-neighbour;
- |Hb| exceeded;
- too few candidates;
- a forced Hb whose gluing with H is not a single path or cycle.

| case | H | |Hb| | configurations | leaves | max branch depth | survivors |
|---|---|---|---|---|---|---|
| snake c=2 | 14-path (4 classes) | 14 | 64 | 64 | 0 | 0 |
| snake c=3 | 2-comp 14 (24) | 14 | 25 | 103 | 6 | 0 |
| snake c=4 | 2-comp 14 (24) | 14 | 145 | 159 | 5 | 0 |
| snake c=4 | 3-comp 15 (1) | 13 | 20 | 20 | 0 | 0 |
| coil c=2 | 14-path (4) | 14 | 64 | 64 | 0 | 0 |
| coil c=4 | 2-comp 14 (24) | 14 | 145 | 159 | 5 | 0 |

Totals: 463 configurations and 569 leaves. Every leaf is a single checkable contradiction.

The tree file numbers classes by 0-based orbit-representative index (the minimum bitmask of each orbit, sorted); `q6_c2_hand.log` uses the same order, but 1-based.

Worked example: snake c = 3, configuration #3.
- H is class index 2, with X = {10000, 01000, 11100} in the 3-cube K on coordinates (1,2,3).
- The forced picks are 10010, 01010 and 11101. U = K^odd lies in O.
- After D0–D3, the tree branches on 10110, 01110, 11001 and 10101. Its five leaves are:
  - a degree-3 vertex at 11101 (two leaves);
  - a forced Hb whose gluing has components (18 vertices, 18 edges), (6, 5) and (1, 0);
  - degree 3 at 10111;
  - degree 3 at 11101 and 10111.

### 4.3 Red-team cross-checks (`q6_crosscheck.py`, log `q6_crosscheck.log`)

- **(1) Q5 control.** The generic completion checker is run on all Q4 LFs as halves. It reproduces the brute-force counts of 14-vertex Q5 snakes by crossing count in coordinate 5, {1: 3072, 2: 3072, 3: 6144, 4: 3072}, and of 14-coils, {2: 2880, 4: 1920}. It finds no 15-vertex snake and no 16-coil.
- **(2) Engine soundness.** On all 15,360 real 14-vertex Q5 snakes and all 4,800 real 14-coils, the certificate engine was given the true crossings, picks and capacities. It never refuted a true configuration: 0 wrong refutations.
- **(3) Generic completion check.** Over all (orbit representative H, X ⊆ ends), with no hand lemmas used, it finds 0 completions in all six cases.
- **(4) Direct Q6 test (independent of (3)).** For each representative H and *every* LF Hb of the complementary (V, k) with |H ∩ Hb| = c, the 28-vertex set H×0 ∪ Hb×1 was tested directly for being an induced path or cycle of Q6. It found 0 objects, over 3,865 / 70,570 / 239,569 / 32,460 / 1,270 / 172,793 pairs.

(3) and (4) are Q5-pair computations equivalent in content to an exhaustive check of the reduced Q6 cases. They are red-team only. The proof uses Lemma 4.6, whose leaves are individually readable.

### 4.4 Human certificate for c = 2 (snake and coil)

By Lemma 4.3, O ⊆ N(x) ∪ N(y). Here x and y have odd distance >= 3, so they have no common neighbours.
- Hence U' := Q5 \ (H ∪ N(x) ∪ N(y)) has 32 − 14 − 8 = 10 vertices, and all of them lie in Hb.
- Hb = U' ∪ {x, y, f_x, f_y}, where f_x and f_y are the picks.

For the 4 classes (log `q6_c2_hand.log`, vertices written coordinate 1 first):
- **Classes 2, 3 and 4.** U' already has a vertex of degree 3 (10111; 01000 and 01111; 01000 respectively). Contradiction.
- **Class 1** (H = 01101‑00101‑00100‑10100‑10110‑11110‑01110‑01010‑01000‑11000‑11001‑10001‑10011‑00011):
  - U' is an 8-path plus the isolated vertices 11100 and 00110.
  - Every component of Hb contains a crossing, so these two vertices must be attached through f_x and f_y.
  - This forces f_x ∈ {11101, 01100} (the free neighbours of x adjacent to 11100) and f_y ∈ {00111, 00010} (those of y adjacent to 00110).
  - No free neighbour of x is adjacent to 00110, and no free neighbour of y is adjacent to 11100.
  - All four combinations create a vertex of degree 3 in Hb:
    - (11101, 00111): at 11101, 00111, 10111, 11111;
    - (11101, 00010): at 00010, 10010, 11101, 11111;
    - (01100, 00111): at 00111, 10111;
    - (01100, 00010): at 00010, 10010.

The coil argument is identical, with Hb a single 14-path through x and y. This certificate is fully human-checkable, given the four representatives of Lemma 4.2(b).

### 4.5 The endpoint gain +1 explained

The proof excludes 28-vertex snakes and 28-vertex coils by the *same* argument. The c = 2 and c = 4 certificate trees for snakes and coils are identical up to the final gluing test. The snake-only cases are:
- odd c (c = 1, 3);
- the unbalanced split (15, 13), which uses the extra component, worth Λ5(3) − Λ5(2) = 1.

All of these die. So the method proves the same vertex bound, <= 27, for both kinds of object. A coil is bipartite, hence has an even number of vertices, so c(6) <= 26 while s(6) + 1 = 27.

**The Q6 endpoint gain of +1 is exactly bipartite parity rounding.** In general, write the gap as (s+1) − c = rounding + genuine (`baseline.log`):

| n | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|
| gap | 0 | 0 | +1 | +3 | +3 |
| rounding | 0 | 0 | 1 | 1 | 1 |
| genuine | 0 | 0 | 0 | +2 | +2 |

So Q7 and Q8 have a genuine endpoint gain of +2, which no rung up to Q6 exercises.

### 4.6 Lines of attack (b)–(d): attempted, with barriers

- **(b) S003–S009-style local weights.** Not attempted as an LP; the optional task-6 LP was not run, for budget reasons. The projection proof replaced it.
  - The S004 §5 inequality only applies to odd n >= 7 (§8).
  - The S009 dual is calibrated at n = 9 and is not transferable to n = 6 without rederivation.
- **(c) Transition-word combinatorics.** Lemma 2.6 gives c_b <= 9 and that every 14-letter factor has all letters. These conditions are necessary only; no contradiction is reached without the projection.
  - One useful corollary: in the c = 3 cube configuration, each b-occurrence is flanked by the two non-K letters, giving factors "dbe" or "ebd".
- **(d) Direct coupling.** This is the halves method itself; it succeeded.

## 5. Red-team, corrections and pivots

Recorded in CORRECTIONS.md.

1. **3-cube correction (mathematics).** An exploration step claimed that three same-type crossings need >= 5 O-neighbours, and hence that the Q6 c = 4 case is forced to the pattern 2+2. This is false: three or four even corners of a 3-cube share its four odd corners. Lemma 2.5(b) is the corrected statement, and the patterns are as in Lemmas 4.4–4.5. The Q5 proof is unaffected.
2. **Completion-checker bug (software).** The first checker rejected Hb components of the form x–p–x' (one vertex adjacent to two crossings). Its first "0 completions in all Q6 cases" result was therefore unsupported.
   - The Q5 brute-force control exposed it: 4,992 vs 6,144 at c = 3, and 768 vs 3,072 at c = 4.
   - After the fix the control matches exactly, and the Q6 result is still 0. That 0 is now independently confirmed by the direct Q6 test.
3. **Propagation rule D3 bug (software).** The candidate count omitted the crossings (X ⊆ H), producing false contradictions. It was caught by inspection; the corrected rule is validated by the soundness control (§4.3(2)).
4. **Q6 c = 1 parity.** This was first stated without the position dependence and then corrected: it is the position d_1 = 13 that makes the crossing minority-type.

Pivot: lines (b) and (c) were dropped in favour of (d) once the type lemmas made the configurations rigid.

## 6. Scalability ledger and the Q9 statement (task 4)

### 6.1 Ledger

| ingredient | class | input at n = 9 (192 edges) | cost and effect at n = 9 |
|---|---|---|---|
| Lemma 2.1 projection/halves | dimension-free | none | applies verbatim |
| Lemma 2.2 Huang–LF bound | dimension-free | none | Λ8(k) <= 128; 2·128 ≫ 193, useless |
| Lemma 2.3 crossing cost/capacity | dimension-free | none | \|O^τ\| >= 31 against a demand of 6: vacuous |
| Lemma 2.4 position parity | dimension-free | needs size-tight halves, i.e. exact Λ8 | inactive unless the halves are forced to be extremal |
| Lemma 2.5 common neighbours / 3-cube | dimension-free | needs \|O^τ\| <= 4 | inactive (that is the n = 6 regime) |
| Lemma 2.6 word facts | dimension-free given s(n−1) | s(8) = 98 (exhaustive literature) | every 99-letter factor uses all 9 letters; c_b <= 64; necessary only |
| Λ_{n−1}(k), small k | exact lower-dimensional input | Λ8(1) = 99 is known; Λ8(k >= 2) is unknown | would need exhaustive Q8 computation, forbidden by the S028 rules |
| classification of extremal halves | exact lower-dimensional input | unknown; Q5 has 4/24/1 classes | presumably enormous in Q8 |
| Q5 c=2 table; Q6 certificate tree | case analysis growing with n | not definable without the two rows above | Q5: 10 rows; Q6: 463 configurations |

### 6.2 The Q9 analogue at 192 edges (stated and attempted)

**Proposition 6.2 (necessary conditions).** Let S be a 192-edge snake in Q9 and b any coordinate, with c = c_b. Then:

(i) Some coordinate has c_b <= 21, every c_b <= 64, and every 99-letter factor contains all 9 letters.

(ii) F and G are LFs of Q8 with |F| + |G| = 193, k_F + k_G = c + 1, and F ∩ G = X. If c = 1, both halves are Q8 snakes and 94 <= |F|, |G| <= 99.

(iii) |O| = 63 + c, |O^τ| >= 31 for each τ, and each crossing has 6 opposite-type O-neighbours (7 at an end of P).

(iv) Lemmas 2.4 and 2.5 hold verbatim.

*Proof.* Lemmas 2.1–2.6, with s(8) = 98 and Λ8(1) = 99 from the literature. ∎

**What it proves.** Only these necessary conditions. No contradiction is obtained at any c, not even c = 1.

### 6.3 The exact barrier (B5)

| n | target L | σ | demand n−3 | c=1 capacity margin 2(s(n−1)+1) − (L+1) | c=1 opposite-type supply \|O^τ\| |
|---|---|---|---|---|---|
| 5 | 14 | 1 | 2 | 1 | 1/1: contradiction |
| 6 | 27 | 4 | 3 | 0 (halves forced) | 2/3: contradiction via position parity |
| 7 | 51 | 12 | 4 | 2 | 6/7: none |
| 8 | 99 | 28 | 5 | 2 | 14/15: none |
| 9 | 192 | 63 | 6 | 5 | 32/32: none |

The method closes only when the supply of opposite-type O-slots is below n − 3 or the halves are capacity-forced. At Q9 the supply exceeds the demand five-fold, and the capacity margin is +5 at c = 1 and grows with c.

The c = 1 class is exactly S028 B4: it needs d_8 <= 5, whereas the best known value is 7. Closing even c = 1 at Q9 needs a proof that d_8 >= 6, which is a statement about pairs of Q8 snakes.

**Conclusion.** The Q5/Q6 proof technique does not scale to s(9) <= 191. Any scaled version needs a genuinely new global ingredient: one that couples the halves beyond counting, used together with acyclicity (B2) and the coil case (B3).

## 7. Q7 stretch (task 5): not achieved

Q7 has σ = 12. For L = 51, Lemma 2.3 is not contradictory even at c = 1, where the supply is 6/7 against a demand of 4. Capacity is not contradictory either: 2Λ6(1) = 54 >= 52.

S028 B4 excludes c = 1 only through d_6 >= 3, which it derives from the exact value s(7) = 50. For a proof of s(7) <= 50 that is circular.

**The Q7 endpoint mechanism.** The gap is +3 = 1 (parity rounding) + 2 (genuine). The genuine +2 is invisible to the counts used here:
- coil halves have k_F + k_G = c and snake halves c + 1;
- an extra component is worth at most Λ6(k+1) − Λ6(k);
- Orland et al. give Λ6(k) <= 26 + k, so that difference is at most 1–2 vertices, and no counting distinguishes a 52-vertex snake from a 50-coil at these slacks.

**Required next inputs:**
- exact Λ6(k) for k <= 4, computer-assisted Q6 lemmas (Q6 is below the Q7 target);
- a structure theorem for near-extremal Q6 halves;
- a proof of d_6 >= 3, with no use of s(7).

## 8. Baseline table, n = 5..8 (task 6; `baseline.log`)

| n | s(n) / c(n) | Huang–LF s <= 2^(n−1)−1 | ladder method (this session) | S004 §5 inequality (odd n >= 7 only) |
|---|---|---|---|---|
| 5 | 13 / 14 | 15 | s <= 13, c <= 14 (hand) | n/a |
| 6 | 26 / 26 | 31 | s <= 26, c <= 26 (computer-assisted at Q5) | n/a (even n) |
| 7 | 50 / 48 | 63 | no closure (σ = 12) | coefficient of s 35/2, of a1 −1/2, RHS 1066 or 1063: s <= 60.9 only if the a1 term is nonnegative, so not a closed bound |
| 8 | 98 / 96 | 127 | no closure | n/a (even n) |
| 9 (reference) | ? | 255 | no closure (§6) | coefficient 22, RHS 5390 or 5387: s <= 245 (S004) |

- **Hashimoto 2026:** closed-form dual bounds for general n exist (Section 5.2), but the PDF is not in the repository and values for n = 5..8 are not reproduced here; Table 2 gives s(9) <= 248.
- **Classical bounds** (Danzer–Klee, Douglas, Solov'eva, Abbott–Katchalski, Snevily, Zémor) are asymptotic and were not evaluated.
- **The optional exact LP** for S009-certificate discovery at n = 6 was not run, for budget reasons.

## 9. Verification inventory (`research/verification/s029/`)

`run_all.sh` rebuilds every log, deterministically, in about 8 minutes on one core. `logs/SHA256SUMS` lists their hashes.

| file | content | label |
|---|---|---|
| `lf_count.c` | Q3–Q5 LF tables, direct DFS | computer-assisted (Lemma 4.2a), method 1 |
| `lf_layers.c` | Q4–Q5 LF tables from layer pairs | method 2 (independent) |
| `burnside.c` | orbit counts 4/24/1 | Lemma 4.2b, second method |
| `s029lib.py` | shared code: orbit marking, completion checker, deduction engine D0–D3 | |
| `q6_certificate.py` | Lemma 4.6 tree (`logs/q6_certificate.txt`) | computer-assisted |
| `q6_c2_hand.py` | data for the human c = 2 certificate (§4.4) | |
| `q6_crosscheck.py` | controls (1)–(2), red-team checks (3)–(4) | red-team |
| `q5_checks.py` | brute-force re-confirmation and lemma checks, n <= 5 (geometry n <= 6); the Q5 c = 2 table | re-confirmation |
| `baseline.py` | ledger and baseline arithmetic | exact arithmetic |

All computation is in dimensions <= 5, except the bounded local Lemma 2.5 check in Q6, which has no snake/coil content. There is no snake or coil search in Q6, no SAT/ILP, and no stochastic or open-ended search.

## 10. Status labels

- **Proved by hand:**
  - Lemmas 2.1, 2.3–2.6, 4.3–4.5;
  - Theorems 3.1 and 3.2;
  - Theorem 4.1 cases c = 0 and c = 1;
  - the c = 2 certificate, given the classes;
  - Proposition 6.2.
- **Prior art:** Lemma 2.2; the projection decomposition (S027 T1, classical in spirit).
- **Computer-assisted (Q5 level, two independent methods):** Lemmas 4.2 and 4.6, and hence Theorem 4.1.
- **Computational re-confirmation only:** the s, c values for n <= 5 and the Q6 cross-checks (3)–(4).
- **Conjectural / open:**
  - any human proof of Λ5(2) = 14 and Λ5(3) = 15;
  - the Q7 rung;
  - d_6 >= 3 without s(7);
  - d_8 >= 6;
  - a coupling ingredient beyond counting (B5).
