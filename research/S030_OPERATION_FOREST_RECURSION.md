# S030 — Operation Forest Recursion (18–19 December 2026)

Branch `claude/hopeful-bohr-v0xr3q`, started from `da9c63c` (S029, branch `claude/gifted-galileo-2s2mk6`; ancestry S028 `0234178`, S027 `a53d753`). Exact-value workstream, under the owner's S028 instruction:
- mathematics first;
- computation limited to verifying candidate objects, exact certificate arithmetic, and small exhaustive checks in dimensions below the target cube;
- no snake or coil search in any target cube.

`main`, `formal/`, `LICENSE`, the frozen S009 <=240 proof, its metadata and the Palomar package are untouched. Edge convention throughout: a snake's length is its number of edges; a coil's length is its number of edges, which equals its number of vertices. Λ_n(k) is measured in **vertices**.

## 0. Outcome

| Result | Status |
|---|---|
| LF projection lemma (Lemma 2.1), defect identity (Lemma 2.3), saturation rule | **Proved by hand.** Red-teamed exhaustively in Q3, Q4 and in Q5 for V >= 11: 113,097,890 (forest, direction) pairs, 0 violations. |
| Recursion R_n(k) >= Λ_n(k) (Theorem 2.6) and its table for n = 5..9, k <= 8 | **Proved** (exact arithmetic over the proved lemmas). Corollary: s(9) <= 250 by capacity alone, weaker than S009's 240. |
| **Parity product** (Lemma 2.9): Λ_n(2^(n−3)) = 2^(n−1) for n >= 4, so Huang's bound is attained; also Λ_8(8) >= 112 and Λ_9(16) >= 224 | **Proved**, with explicit objects verified directly in Q6–Q9. This is the linear-forest version of S028 B2. |
| **Unconditional recursion barrier** (Theorem 2.10): for every valid input, R_7(1) >= 56, R_8(1) >= 112, R_9(1) >= 224 | **Proved** (explicit construction plus monotonicity). No counting refinement of this kind can prove s(7) <= 54, s(8) <= 110 or s(9) <= 222. This makes B1/B5 rigorous at the level of linear forests. |
| Λ5(1) <= 14, Λ5(2) <= 14, Λ5(3) <= 15 (Theorem 3.1) | **Proved by hand**: two Q4 residual lemmas with short case trees. This also replaces S029's 10-row table. |
| s(6) <= 26 and c(6) <= 26 without the Q5 classification (Theorem 4.2) | **Proved, computer-assisted at the Q5 level**: a classification-free saturation certificate (2,263 configurations, 5,385 leaves). All its inputs are now human. **Not fully human**: the barrier is the size of the certificate. |
| Q7 rung, s(7) <= 50 | **Not achieved.** Every c = 1..7 passes every counting test, and by Theorem 2.10 no counting refinement closes it. The c = 1 structure is recorded (§5). The blocker is a structure theorem for pairs of near-extremal Q6 snakes, or an owner-approved Q6-level saturation run. |
| Q9 at 192 edges | **Stated** (Proposition 6.1): necessary conditions only. By Theorem 2.10 every crossing count passes every counting test. One new coupling ingredient was attempted: Huang-slack augmentation (Lemma 6.3, Corollary 6.4). It is proved, but it does not close; its barrier is recorded. |

The repository bound is unchanged: 191 <= s(9) <= 240. No new record is claimed.

**Main finding.** S029's barrier B5 said "the method works only at capacity". S030 makes this an unconditional theorem about the recursion. Linear forests with a moderate number of components fill Huang's bound: a partition of Q4 into two 2-component induced linear forests lifts to an induced LF of Q_n with exactly 2^(n−1) vertices. So any argument whose only global input about the halves is "they are induced linear forests of Q_{n−1}" is too weak from Q7 upward, by a margin that grows with n: 56 vs 52 at Q7, 112 vs 100 at Q8, 224 vs 193 at Q9.

From Q7 upward, the proof has to use structure that halves of a snake have and general linear forests lack:
- the saturation rule (§4), which is where Q6 closes;
- connectivity of the lift;
- the S009-type local exterior profiles.

## 1. Prior art and listings

**Listings**, refreshed 18 December 2026 and unchanged from S029:
- Leaps in Bounds: 191 (Orland et al., arXiv 2607.15270) to 247 (Lean certificate, 2026-12-10).
- minortriad (Tom Ace), n = 9: snake 191, coil 192.

**Prior art relevant to S030:**
- **Orland et al., App. D (snakepit).** Maximum edges of an induced LF: Λ(n) = 1, 2, 4, 7, 13, 26, 52 for n = 1..7, with minimal component counts 1, 1, 1, 1, 1, 1, 4. The Q7 value is CP-SAT computer-assisted. Our product (Lemma 2.9) gives a 4-component LF of Q7 with 56 vertices and 52 edges. That attains their Q7 maximum with their k_min = 4, so under their computation Λ7(4) = 56 exactly. Likewise our 2-component LF of Q6 with 28 vertices (26 edges) gives Λ6(2) = 28 exactly. For Q8, the product gives an LF with 104 edges (112 vertices, 8 components). We know of no published value for Q8 and claim no novelty.
- **S028 B2 (this repository).** The parity lift of a partition of Q4 into two induced 8-cycles. Lemma 2.9 is the same construction applied to linear forests.
- **Huang (2019)** for A_n² = nI.
- **Laplante–Naserasr–Sunny (MFCS 2020; ECCC 2020).** Every set of 2^(n−1)+1 vertices of Q_n contains an edge whose endpoint degrees have product >= n. This refines Huang. Relevant to Lemma 6.3; not used in any proof.
- **The literature for s(5), s(6) and c(5), c(6)** is as in S029 §1. Kautz 1958, Davies 1965 and Adelson–Alter–Curtz 1973 remain **not read**, so the novelty statement of S029 §1 stands unchanged. We know of no computer-free proof of Λ5(2) <= 14 or Λ5(3) <= 15.

## 2. Linear-forest theory, the recursion and its barrier

**Notation.**
- An *LF* is an induced linear forest of Q_n. Λ_n(k) is the maximum number of vertices of an LF with exactly k components (−∞ if there is none).
- The type of a vertex is its weight mod 2.
- For an LF T, a coordinate b, and π the deletion of b, write:
  - c = c_b(T) for the number of T-edges in direction b;
  - F = π(T ∩ {x_b = 0}) and G = π(T ∩ {x_b = 1});
  - X = F ∩ G;
  - P for the glued graph on F ∪ G whose edges are the edges of F and the edges of G;
  - O = Q_{n−1} \ (F ∪ G), and O^τ for its vertices of type τ.
- For a non-crossing vertex v of P, its *own half* H(v) is whichever of F, G contains it.

### Lemma 2.1 (LF projection; proved, LF version of S029 L2.1)
Let T be an LF of Q_n with V vertices and k components, and let b be a coordinate with c = c_b(T). Then:
- (a) F and G are LFs of Q_{n−1} and |F| + |G| = V.
- (b) X = F ∩ G is exactly the set of the c *crossing points*, the images of the b-edges, and X is independent.
- (c) Every crossing has degree <= 1 in F and in G.
- (d) The components of F (resp. G) are the maximal sub-paths of T in layer 0 (resp. 1). Hence:
  - k_F + k_G = k + c;
  - |k_F − k_G| <= k;
  - c <= 2 min(k_F, k_G).
- (e) P is a linear forest with V − c vertices and exactly k components.
- (f) *No chord at a crossing:* every Q_{n−1}-neighbour of a crossing that lies in F ∪ G is a P-neighbour of it.
- (g) *Crossing cost:* a crossing x has exactly n − 1 − deg_P(x) >= n − 3 neighbours in O, all of the type opposite to x.
- (h) *Word fact:* c_b <= ⌊(V + k)/3⌋.

*Proof.*
- (a) Each layer of T is an induced subgraph of an induced LF.
- (b) If v ∈ F ∩ G, then v×0 and v×1 lie in T and are adjacent; since T is induced, the b-edge is a T-edge. If crossings x and x' were adjacent, x×{0,1} and x'×{0,1} would induce a 4-cycle in T.
- (c) x×0 has at most two T-neighbours, and one of them is x×1.
- (d) Cut each component path of T at its b-edges. This gives segments that alternate between the layers, so component i, with c_i b-edges, contributes c_i + 1 segments, split between the two layers as evenly as alternation forces. Two segments in the same layer are vertex-disjoint, and they are non-adjacent: an edge between them would be a T-edge inside the layer, which would merge them. So the segments are exactly the components of F and G. The bound c <= 2k_F holds because each crossing is an end of an F-segment and each segment has two ends; likewise for G.
- (e) P is the image of T with its c b-edges contracted. Contracting c edges of a linear forest leaves a linear forest with the same number of components.
- (f) If u ∈ F and u ~ x, then u×0 ~ x×0 in T, so ux is an F-edge. The same holds for G.
- (g) This follows from (f) and bipartiteness.
- (h) In an induced path, equal letters of the transition word are at least 3 apart: if they were 2 apart, v_i ~ v_{i+3} would be a chord. So a component with e_i edges has at most ⌊(e_i+2)/3⌋ b-edges. Summing, with Σ e_i = V − k, gives the bound. ∎

**Red-team** (`lf_proj_check.c`, log `lf_proj_check.log`). Checks (a)–(h) and Lemma 2.3 were run on every LF and every direction:

| cube | LFs | (forest, direction) pairs | violations |
|---|---|---|---|
| Q3 | 172 | 282 | 0 |
| Q4 | 14,910 | 38,216 | 0 |
| Q5, V >= 11 | 27,623,180 | 113,097,890 | 0 |

**Lemma 2.2 (Huang–LF bound; prior art).** An LF of Q_n (n >= 4) has at most 2^(n−1) vertices. (S029 L2.2.)

### Lemma 2.3 (defect identity; proved)
Let κ be the number of components of P (κ = k by Lemma 2.1(e); κ = 0 for the cycle of a coil). Let δ_τ := Σ_{v ∈ P^τ} (2 − deg_P v). Then

δ_τ = κ − (|P^{1−τ}| − |P^τ|), and δ_0 + δ_1 = 2κ.

*Proof.* P is bipartite, so e(P) = Σ_{v∈P^τ} deg_P v for each τ. Also e(P) = |P| − κ. ∎

**Saturation rule.** Since |O^τ| = 2^(n−2) − |P^τ|, knowing |O^τ| exactly fixes |P^τ| and therefore the *defect budget* δ_τ. A non-crossing vertex v has deg_P(v) equal to its number of own-half neighbours, by Lemma 2.1(d) and the definition of P. So, apart from a total deficit of δ_τ, every type-τ non-crossing vertex of P has **exactly two own-half neighbours**. A vertex of own-half degree 0 uses 2 units of budget. This weighted form is the one needed; see the CORRECTIONS entry in §7.

When |O| is small, the rule is very rigid. It is the engine of both §3 and §4.

**Lemma 2.4 (capacity and incidence; S029 L2.3–2.5).** Let c_t be the number of crossings of type t.
- Each has >= n − 3 neighbours in O^{1−t}.
- Two vertices of equal type have 0 or 2 common neighbours. So the incidence between the type-t crossings and O^{1−t} contains no K_{2,3} and no K_{3,2}.
- For k = 1, S029's position parity applies.

### Theorem 2.6 (projection recursion; proved)
Let U(j) >= Λ_{n−1}(j) for all j, with U(0) = 0. Call c *admissible* for (V, k) if:
- **c = 0:** V <= U(k).
- **c >= 1:**
  - c <= ⌊(V+k)/3⌋;
  - some split k_F + k_G = k + c with |k_F − k_G| <= k and min(k_F, k_G) >= ⌈c/2⌉ has U(k_F) + U(k_G) >= V;
  - some type distribution (|P^0|, |P^1|) with |P^0| + |P^1| = V − c, |P^0 − P^1| <= k and |P^τ| <= 2^(n−2), together with a crossing type split (c_0, c_1), passes the pair-counting incidence test of Lemma 2.4 against |O^{1−t}|.
- **k = 1 and c ∈ {1, 2}:** the position parity of the crossing types holds.

Let R_n(k) be the largest V <= 2^(n−1) such that V − k is a sum of n admissible values. Then Λ_n(k) <= R_n(k), and R is monotone in U.

*Proof.* Every condition is a necessary condition for each coordinate (Lemmas 2.1–2.4), and Σ_b c_b = V − k. Monotonicity: every test only gets easier when U grows. ∎

**Table** (`recursion.py`, log `recursion.log`). R_n(k) for k = 1..8, in vertices:

| inputs | n=5 | n=6 | n=7 | n=8 | n=9 |
|---|---|---|---|---|---|
| A: Huang only from Q4 | 15,16,16,16,16,16,15,15 | 29,30,31,32,32,32,32,32 | 59,60,61,61,62,63,64,64 | 122,122,122,122,123,124,125,125 | 251 (all k) |
| B: exact Λ4 and Λ5 (S029) as Q6 input | — | 29,30,31,32,31,32,31,32 | as A | as A | 251 |
| C: literature seeds Λ6(1)=27, Λ6(k)<=26+k; Λ7(1)=51, Λ7(k)<=52+k; Λ8(1)=99 | — | as B | as A | 119,120,121,122,123,124,125,125 | 251 |

The truth for comparison:
- Λ5 = 14, 14, 15, 16, 15, 16, 15, 16 (S029);
- Λ6(1) = 27, Λ7(1) = 51, Λ8(1) = 99;
- snakepit: 26 edges in Q6, 52 in Q7.

**Corollary 2.7.** s(9) <= 250 by capacity counting alone. At V = 252 the least admissible c is 28 > 27 = ⌊251/9⌋. This is weaker than S009's 240 and is recorded only as the measure of what pure capacity gives.

### Theorem 2.8 (minimal-input bounds; proved; `recursion_barrier.py`)
Monotonicity gives lower bounds on what the recursion can ever prove, from lower bounds on Λ_{n−1}. Using only the deletion floor L_m(k) = Λ_m(1) − (k − 1), and the exact table at m = 5, gives:

R_6(1) >= 29, R_7(1) >= 48, R_8(1) >= 91, R_9(1) >= 179.

The n = 6 instance is decisive: counting cannot prove s(6) <= 27. The others are too weak to decide anything, which is why Lemma 2.9 is needed.

### Lemma 2.9 (parity product; proved)
Let A and B be disjoint LFs of Q_m, and j >= 1. Then

T = {(v, u) ∈ Q_m × Q_j : v ∈ A if |u| is even, v ∈ B if |u| is odd}

is an LF of Q_{m+j} with 2^(j−1)(|A| + |B|) vertices and 2^(j−1)(k_A + k_B) components.

*Proof.* An edge inside a layer u is an edge of A or of B. An edge between layers u ~ u' (of opposite parity) joins (v, u) and (v, u'), which needs v ∈ A ∩ B = ∅. So T is the disjoint union of 2^j induced copies of A or B, with no edges between them. ∎

**Explicit bases** (`lf_constructions.py`; each verified by direct check, and every product object verified as an induced LF of Q_6..Q_9):

*Q5: two disjoint 13-edge snakes (14 vertices each).*
- C = 11010 11011 11001 11101 01101 01100 01000 00000 10000 10100 10110 00110 00111 00011 (word 5431532134153).
- D = 11000 11100 11110 11111 01111 01011 01010 00010 10010 10011 10001 00001 00101 00100. D is the image of C under the swap of coordinates 3 and 5 followed by translation by e_4.
- The four vertices of Q5 outside C ∪ D each have >= 2 neighbours in C and >= 2 in D.

*Q4: an exhaustive scan* gives max |A| + |B| = 14, 15, 16, 15, 16 for disjoint LFs with k_A + k_B = 2..6. The extremal pairs:
- **k_A + k_B = 2:** two disjoint 7-vertex snakes.
- **k_A + k_B = 3:** a 7-vertex snake and an 8-vertex LF with 2 components.
- **k_A + k_B = 4:** a **partition of Q4 into two 8-vertex LFs with 2 components each**:
  - A = {0000, 1000, 1010, 0110, 1110, 0001, 1101, 0011};
  - B = {0100, 1100, 0010, 1001, 0101, 1011, 0111, 1111}.

**Consequences.** Each product below is given as (vertices, components):

| | from C, D | Q4, s = 2 | Q4, s = 3 | Q4, s = 4 |
|---|---|---|---|---|
| Q6 | (28, 2) | (28, 4) | (30, 6) | (32, 8) |
| Q7 | (56, 4) | (56, 8) | (60, 12) | (64, 16) |
| Q8 | (112, 8) | (112, 16) | (120, 24) | (128, 32) |
| Q9 | (224, 16) | (224, 32) | (240, 48) | (256, 64) |

In particular Λ_n(2^(n−3)) = 2^(n−1) for every n >= 4: Huang's bound is attained, with 2^(n−3) components. Deleting an interior vertex of a component with >= 3 vertices adds one component and loses one vertex, so from a base (V_0, k_0) one gets Λ(k) >= V_0 − (k − k_0) for every k up to k_0 plus the number of available splits.

### Theorem 2.10 (unconditional recursion barrier; proved)
Let f_m(k) be the maximum of:
- the independent-set bound k;
- the deletion floor of the published longest snakes;
- the split product bounds above (for m = 5, the exact S029 table).

Then f_m(k) <= Λ_m(k), so f is dominated by every valid input. Evaluating the recursion at f (log `lf_constructions.log`):

| n | f_{n−1}(1..12) | R_n(1) at f | the recursion cannot prove |
|---|---|---|---|
| 6 | 14,14,15,16,15,16,15,16,15,14,13,14 (exact) | 29 | s(6) <= 27 |
| 7 | 27,28,27,28,27,30,29,32,31,30,29,28 | **56** | s(7) <= 54 |
| 8 | 51,50,49,56,55,54,53,56,55,54,53,60 | **112** | s(8) <= 110 |
| 9 | 99,98,97,96,95,94,93,112,111,110,109,108 | **224** | s(9) <= 222 |

Moreover, at f every length V ∈ [52, 56] (n = 7), [100, 112] (n = 8) and [193, 224] (n = 9) passes every test. For n >= 7 the values are the same if the published snakes are dropped and only the products are used.

**So every counting test of Theorem 2.6, and any refinement of them that depends on the halves only through "LF of Q_{n−1} with k components", is unable to exclude a 192-edge snake in Q9.** For any valid input this holds unconditionally. It supersedes the conditional version recorded mid-session (`recursion_barrier.log`, last block: floors Λ_8(k) >= 99 for k <= 12 would give R_9(1) = 198).

**Where the recursion loses, precisely.**
- At Q9 the average crossing count is 192/9 ≈ 21.3. The halves therefore have about 11 components, and 11-component LFs of Q8 can have about 110 vertices. The split test is passed with a margin of about 30.
- The capacity test cannot compensate. It sees 63 + c slack slots against a demand of 6 per crossing.
- The recursion is blind to the facts that F and G come from a *single* path and that P must be *one* path. Those facts enter only through the saturation rule and the final acyclicity/connectivity check.

## 3. Q5 by hand: Λ5(1) <= 14, Λ5(2) <= 14, Λ5(3) <= 15

### Theorem 3.1 (proved by hand)
Λ5(1) <= 14, Λ5(2) <= 14 and Λ5(3) <= 15. With S029's explicit examples, these are equalities.

**Reduction.**
- Deleting an end vertex of a component with >= 2 vertices keeps k. Deleting an isolated vertex lowers k by one.
- Hence a (16, 2)-LF yields a (15, 2)- or a (15, 1)-LF, and longer snakes contain 15-vertex snakes.
- With Huang's bound V <= 16, it suffices to exclude (V, k) = (15, 1), (15, 2) and (16, 3).
- In each case V − k <= 14 edges are spread over 5 coordinates. So some coordinate has c <= 2, and we project along it.
- **c = 0** is excluded by Huang in Q4 (V > 8).
- Halves have at most 8 vertices (Huang in Q4).
- In Q4, |O| = 16 − (V − c), and every crossing needs >= 4 − 2 = 2 O-neighbours of the opposite type (Lemma 2.1(g)).

**Fixed notation in Q4.**
- Square: x = 0000, o = 1000, y = 1100, o' = 0100.
- Odd vertices: a = 0010, b = 0001, p1 = 1110, p2 = 1101, p3 = 1011, p4 = 0111.
- Even vertices: e1 = 1010, e2 = 0110, e3 = 1001, e4 = 0101, e5 = 0011, e6 = 1111.

Adjacency:

| vertex | neighbours |
|---|---|
| a | x, e1, e2, e5 |
| b | x, e3, e4, e5 |
| p1 | e1, e2, y, e6 |
| p2 | e3, e4, y, e6 |
| p3 | e1, e3, e5, e6 |
| p4 | e2, e4, e5, e6 |
| o | x, y, e1, e3 |
| o' | x, y, e2, e4 |
| e6 | p1, p2, p3, p4 |

#### Lemma 3.3 (square residual)
Suppose:
- F and G are LFs of Q4 with F ∩ G = {x, y};
- each crossing has at most one neighbour in F and one in G;
- O ⊇ {o, o'}, and O \ {o, o'} is empty or a single even vertex w;
- Σ over odd P-vertices of (2 − own-half degree) <= 1;
- the glued graph P is acyclic.

Then no such pair exists. The same conclusion holds a fortiori with budget 0.

*Proof.*
- **Setup.** All odd vertices other than o and o' lie in P, and neither crossing is adjacent to w. So deg_P(x) = 2, with P-neighbours a and b, and deg_P(y) = 2, with P-neighbours p1 and p2. Each crossing has one P-neighbour in each half. Swapping the layers, we may assume a ∈ F and b ∈ G. Exactly one of p1 and p2 is in F.
- **Symmetries.** The stabiliser of {x, y} and {o, o'} has order 8. It is generated by:
  - the swap 1↔2;
  - the swap 3↔4 combined with the layer swap;
  - translation by 1100.
  The orbits of w are {e1, e2, e3, e4} and {e5, e6}. So w ∈ {none, e5, e1}.

**w = none (all 8 even vertices in P).** The swap 3↔4 together with F↔G fixes the normalisation, so we may assume e5 ∈ F.
- Then a ∈ F has the F-neighbours x and e5, which forces e1, e2 ∈ G.
- p1 ∈ G would have the three G-neighbours e1, e2, y. So p1 ∈ F, and then p2 ∈ G.
- **(β) e6 ∈ G.**
  - p1 has only the F-neighbour y, so it is the unique defect.
  - p2 ∈ G has the G-neighbours y and e6, so e3, e4 ∈ F.
  - Then b ∈ G has only the G-neighbour x: a second defect. Contradiction.
- **(α) e6 ∈ F.**
  - e6 ∈ F already has the F-neighbour p1, and p2 ∈ G. So p3 and p4 are not both in F.
  - **(p3, p4) = (F, G):**
    - p3 has the F-neighbours e5 and e6, so e3 ∈ G.
    - p2 then forces e4 ∈ F, since e3 and e4 cannot both be in G.
    - p4 ∈ G has only the G-neighbour e2: it is the defect, and b has degree 2.
    - The halves are F ⊇ path x–a–e5–p3–e6–p1–y and G ⊇ path x–b–e3–p2–y. Glued, they give the cycle x a e5 p3 e6 p1 y p2 e3 b. Contradiction.
  - **(G, F):** this is the image of (F, G) under the swap 1↔2, which fixes the normalisation. Cycle.
  - **(G, G):**
    - p3 and p4 have G-degrees 1 + [e3 ∈ G] and 1 + [e4 ∈ G].
    - The budget forces at least one of e3, e4 into G, and p2 forbids both.
    - If e3 ∈ G, it has the G-neighbours b, p2, p3. If e4 ∈ G, it has b, p2, p4. Either way there is a degree-3 vertex. Contradiction.

**w = e5 = 0011.** Here a ∈ F has the F-degree 1 + [e1∈F] + [e2∈F], and b ∈ G has the G-degree 1 + [e3∈G] + [e4∈G].
- **(A) p1 ∈ F, p2 ∈ G.**
  - **If e6 ∈ F:**
    - p1 forces e1, e2 ∈ G, so a is the defect.
    - b and p2 need exactly one of e3, e4 in G. By the swap 1↔2 we may assume e3 ∈ G and e4 ∈ F.
    - p3 is forced into G, since p3 ∈ F would be a second defect.
    - Then e3 ∈ G has the G-neighbours b, p2, p3: degree 3. Contradiction.
  - **If e6 ∈ G:**
    - p2 forces e3, e4 ∈ F, so b is the defect.
    - p1 needs exactly one of e1, e2 in F. We may assume e1 ∈ F.
    - p3 is forced into F.
    - Then e1 ∈ F has the F-neighbours a, p1, p3: degree 3. Contradiction.
- **(B) p1 ∈ G, p2 ∈ F.**
  - If e6 ∈ F, then p2 forces e3, e4 ∈ G, and b has G-degree 3.
  - If e6 ∈ G, then p1 forces e1, e2 ∈ F, and a has F-degree 3. Contradiction.

**w = e1 = 1010.** Now a ∈ F has the F-degree 1 + [e2∈F] + [e5∈F], and b ∈ G has the G-degree 1 + [e3∈G] + [e4∈G] + [e5∈G], which is at most 2.
- **(A) p1 ∈ F, p2 ∈ G.**
  - **e6 ∈ G.** Then p2 forces e3, e4 ∈ F.
    - **e2 ∈ G:** p1 is a defect, a forces e5 ∈ F, and then b is a second defect. Contradiction.
    - **e2 ∈ F:** a forces e5 ∈ G, and b has degree 2.
      - **p3 ∈ G:** e5 forces p4 ∈ F, and then e2 has the F-neighbours a, p1, p4: degree 3. Contradiction.
      - **p3 ∈ F:** p3 is the defect, and e2 forces p4 ∈ G. The halves contain the paths x–a–e2–p1–y and x–b–e5–p4–e6–p2–y. Glued, they give a cycle. Contradiction.
  - **e6 ∈ F.** Then p1 forces e2 ∈ G.
    - **e5 ∈ G:** a is a defect, b forces e3, e4 ∈ F, and then p2 is a second defect. Contradiction.
    - **e5 ∈ F:** b and p2 force exactly one of e3, e4 into G.
      - **e3 ∈ G:** p4 is forced into G and is the defect, and p3 ∈ F. The halves contain x–a–e5–p3–e6–p1–y and x–b–e3–p2–y. Cycle. Contradiction.
      - **e4 ∈ G:** p3 has all of e3, e5, e6 in F. In F it would have degree 3; in G it would have degree 0, which uses 2 > 1 units of budget. Contradiction.
- **(B) p1 ∈ G, p2 ∈ F.**
  - **e2 ∈ G:** p1 forces e6 ∈ F, p2 forces e3, e4 ∈ G, and b has degree 3. Contradiction.
  - **e2 ∈ F:** a forces e5 ∈ G, b forces e3, e4 ∈ F, and p2 has degree 3. Contradiction. ∎

#### Lemma 3.4 (single-crossing residual)
Suppose:
- F and G are LFs of Q4 with F ∩ G = {x};
- O = {o, o'};
- every odd P-vertex has own-half degree exactly 2.

Then no such pair exists.

*Proof.*
- x has the P-neighbours a and b, one in each half. We may assume a ∈ F and b ∈ G. Then exactly one of e1, e2, e5 is in F (rule for a), and exactly one of e3, e4, e5 is in G (rule for b).
- **(i) e5 ∈ F.** Then e1, e2 ∈ G. By the swap 1↔2 we may assume e3 ∈ F and e4 ∈ G.
  - In either half, p1 (neighbours e1, e2 ∈ G, plus y and e6) forces y, e6 ∈ F.
  - Then p2 (neighbours e3 ∈ F, e4 ∈ G, y ∈ F, e6 ∈ F) has F-degree 3 or G-degree 1. Contradiction.
- **(ii) e5 ∈ G.** Then e3, e4 ∈ F, and we may assume e1 ∈ F and e2 ∈ G.
  - p2 forces y, e6 ∈ G.
  - Then p1 (neighbours e1 ∈ F, e2, y, e6 ∈ G) has F-degree 1 or G-degree 3. Contradiction. ∎

**Proof of Theorem 3.1.**

*(16, 3).*
- **c = 1:** |O| = 1 < 2. Contradiction.
- **c = 2:**
  - |O| = 2, and both crossings need two opposite-type O-neighbours. So x, y and o, o' form a square. By symmetry this is the fixed square, and O = {o, o'}.
  - All 8 even vertices lie in P (8 of them) and 6 odd vertices lie in P. So δ_odd = 3 − (8 − 6) = 1.
  - Lemma 3.3 with w = none applies. Contradiction.

*(15, 2).*
- **c = 1:**
  - |O| = 2 ⊂ N(x), so δ_odd = 2 − (8 − 6) = 0.
  - Lemma 3.4 applies. Contradiction.
- **c = 2:**
  - |O| = 3. Crossings of opposite types would need 2 + 2 > 3 O-vertices, so x and y have the same type.
  - If |O^odd| = 3, then δ_odd = 2 − (8 − 5) < 0. So O = {o, o', w} with w even, and δ_odd = 2 − (7 − 6) = 1.
  - Lemma 3.3 applies. Contradiction.

*(15, 1).*
- **c = 1:** δ_odd = 1 − (8 − 6) < 0. Contradiction.
- **c = 2:** as in (15, 2) but with δ_odd = 0. Lemma 3.3 a fortiori. ∎

**Checks** (`q5_residual.py`, log `q5_residual.log`):
- Exhaustive Q4 labellings satisfy no hypothesis set of Lemma 3.3 (every w, budget 0 or 1) or of Lemma 3.4.
- **Independent direct test.** Lifting every residual pair to Q5 gives only LFs with (16, >= 4) and (15, >= 3) components, so none with the excluded (V, k).
- **Hand-tree cross-check.** The local rules alone leave 8 survivors for w = none, 0 for w = e5 and 4 for w = e1. All of them have a glued cycle, exactly the cycle leaves above times the layer-swap and normalisation symmetries.

This replaces the S029 Q5 table, and S029's Q5 proofs of s(5) <= 13 and c(5) <= 14 are unaffected.

## 4. Q6: a classification-free certificate (Theorem 4.2)

### Theorem 4.2
s(6) <= 26 and c(6) <= 26.

*Status:* proved, computer-assisted at the Q5 level. **All inputs are now human.** No Q5 classification is used, and there is no Q6 enumeration.

*Proof structure.*
1. **Reduction, c = 0 and c = 1.** As in S029 §4.1, by hand, now with Λ5(1) = 14 from Theorem 3.1.
2. **Half sizes and component counts.** As in S029's table, by hand from Theorem 3.1:
   - snake c = 2: (14, 14), components (2, 1);
   - c = 3: (14, 14), (2, 2);
   - snake c = 4: (14, 14) or (15, 13), (3, 2);
   - coils: (14, 14).
3. **Type lemmas.** S029 Lemmas 4.3–4.5, by hand. These fix X, the picks and the part of O they force:
   - c = 2: O = N_O(x) ∪ N_O(y) with |O^τ| = 3;
   - c = 3 and c = 4 with pattern (4,0) or (3,1): the 3-cube configuration;
   - c = 4 with pattern (2,2): two squares.
4. **Saturation certificate.** A labelling of the remaining Q5 vertices by F/G/O, closed by four rules:
   - **R1, own-half degree:** a non-crossing vertex has at most 2 own-half neighbours, and a crossing at most 1 per half;
   - **R2, the saturation budget δ_τ (Lemma 2.3, weighted);**
   - **R3, exact capacities |O^τ|;**
   - **R4:** halves acyclic, and the final glue is a single path (or cycle) with the prescribed sizes and component counts.

   The tree branches on one vertex, with one-level lookahead. Every leaf is a single named contradiction. Full trees are in `logs/q6_c2_tree.txt` and `logs/q6_c34_tree.txt`:

| case | configurations (orbits) | leaves | max depth | survivors |
|---|---|---|---|---|
| snake c=2 | 36 | 413 | 14 | 0 |
| coil c=2 | 25 | 149 | 10 | 0 |
| snake c=3 (3-cube) | 2 | 832 | 14 | 0 |
| snake c=4 (4,0) | 3 | 530 | 14 | 0 |
| coil c=4 (4,0) | 3 | 152 | 11 | 0 |
| snake c=4 (3,1), sizes (15,13) | 174 | 724 | 10 | 0 |
| snake c=4 (2,2) | 1,326 | 1,723 | 10 | 0 |
| coil c=4 (2,2) | 694 | 862 | 8 | 0 |
| **total** | **2,263** | **5,385** | | **0** |

The patterns (0,4) and (1,3) are images of (4,0) and (3,1) under a unit translation, which swaps types.

*Engine validation (independent; `engine_control.py`).* The engine is started from the true X and O of every Q5 object projected along coordinate 5, with the objects enumerated by S029's `lf_count.c`. The test is soundness (no real object refuted) and completeness (SURVIVES leaves = real objects, group by group):

| (V, k) | real objects | SURVIVES leaves | groups with a mismatch |
|---|---|---|---|
| (14, 1) | 15,360 | 15,360 | 0 |
| (13, 1) | 84,480 | 84,480 | 0 |
| (14, 2) | 57,984 | 57,984 | 0 |
| (15, 3) | 1,536 | 1,536 | 0 |

*Comparison with S029.*
- S029's certificate: 463 configurations and 569 leaves. It is smaller, but rests on the computer-assisted Λ5 enumeration and the 4/24/1 orbit classification.
- S030's certificate: rests only on hand lemmas, but is about ten times larger.
- **Barrier to "fully human".** Without the classification, the free vertices of the extremal half are unlabelled, and the tree has to branch on them. The number of leaves is governed by the (2,2)-square families (1,326 + 694 configurations). A human proof would need a structural lemma that pins the extremal Q5 halves (for example "a 14-vertex Q5 snake contains a 3-cube configuration of type …"), or the hand classification of the 4 snake classes. Candidate: apply Lemmas 3.3–3.4 to (14, 1) and (14, 2) at c <= 2. This is listed for S031.

### 4.4 The endpoint gain in the saturation calculus
**Proposition 4.3 (proved).** For snakes, δ_0 + δ_1 = 2 (κ = 1). For coils, δ_0 = δ_1 = 0 (κ = 0).

So the local difference between a snake and a coil is exactly two units of degree deficit, plus k_F + k_G = c + 1 against c. The certificate measures the effect: snake trees are 2–3 times larger (413 vs 149, 530 vs 152, 1,723 vs 862).

**Corollary (barrier).** The defect budget is 2κ in every dimension. In Q9 at c = 1 it is (1, 1), so the budget never grows. The rigidity that closes Q5 and Q6 comes instead from the **smallness of |O| = σ + c**:
- Q5: 1–3;
- Q6: 6–8;
- Q7 (c = 1): 13;
- Q9: 64–84.

The genuine endpoint gain of +2 at Q7 and Q8 (S029 §4.5) is **not** explained by this calculus. It must come from global structure. This is recorded as open.

## 5. Q7 rung: status and exact blockers

**Counting.** At V = 52 with the literature inputs, every c = 1..7 passes every test (`recursion_barrier.log`). By Theorem 2.10, every V ∈ [52, 56] passes for *any* valid Q6 input. So no case 2 <= c <= 7 closes by capacity or parity: task 3(b) is answered negatively and unconditionally. In particular, the S029 hope of closing c >= 2 via R_6 is refuted: R_6 from exact Q5 data is 29, 30, 31, 32, 31, 32, 31, 32, already weaker than the literature values.

**Proposition 5.1 (c = 1 structure; proved, necessary conditions).** Let S be a 52-vertex snake of Q7 with c_b = 1. Then:
- F and G are snakes of Q6 with |F| + |G| = 52, and |F|, |G| ∈ {25, 26, 27} (Λ6(1) = 27: S029 Theorem 4.1, or S030 Theorem 4.2).
- P is an induced-in-halves path with 51 vertices, split 26/25 by type, τ0 = type(p_0). Hence |O^{τ0}| = 6, |O^{1−τ0}| = 7, and the budget is (δ_{τ0}, δ_{1−τ0}) = (2, 0). So every type-(1−τ0) vertex of P has own-half degree exactly 2.
- The crossing x is interior and has exactly 4 O-neighbours of the opposite type. It has type 1−τ0 iff |F| = 26 (position parity).
- The number of chords (Q6-edges inside F ∪ G that are not P-edges, necessarily between F\x and G\x) is exactly 64 + e(O).
  - *Proof:* 6·51 = 2(50 + ch) + e(P, O), and e(P, O) = 6·13 − 2e(O).
- The halves projected to Q5 have individual slack 32 − |F| = 5..7. So the halves of the halves are not near-rigid: |O_F| >= 37 in Q6.

**Blocker.** Excluding c = 1 (the S028 quantity d_6 >= 3) requires a structure theorem for two Q6 snakes that share exactly one endpoint, are disjoint otherwise and have no chord at x, covering 51 of the 64 vertices. That is a joint property of a pair, so the saturation rule in Q6 applies, with |O| = 13 and budget (2, 0). Its Q6-level tree is a Q6 computation of unknown size. Under the owner's rule it needs approval and was not run.

A hand route would project each half to Q5 and use Theorem 3.1. But near-extremal Q6 snakes (25–27 vertices) have Q5 halves with up to 7 units of slack, so §3's rigidity is absent.

**Task 3(c).** See §4.4. The +2 is not produced by any local rule.

## 6. Q9 at 192 edges

### Proposition 6.1 (necessary conditions; proved)
Let S be a 193-vertex snake of Q9 (192 edges). Then:
- min_b c_b <= 21, and c_b <= 64 for every b.
- For every b with c = c_b:
  - the halves are LFs of Q8 with |F| + |G| = 193 and k_F + k_G = c + 1;
  - P is a path with 193 − c vertices;
  - |O| = 63 + c;
  - each crossing has >= 6 O-neighbours, all of the opposite type, with no K_{2,3} in the incidence;
  - the budget is δ_0 + δ_1 = 2.
- At c = 1 the halves are Q8 snakes with |F| + |G| = 193, a margin of +5 against 2·99.

By Theorem 2.10, every c passes every counting test for any valid Q8 input. **B5 in terms of R_8:** R_8(1) >= 112 > 99 = Λ8(1), and R_9(1) >= 224 > 193.

### Lemma 6.3 (Huang slack augmentation; proved)
If H ⊆ V(Q_n) and λ_max(A_n[H]) < √n for Huang's signed matrix A_n, then |H| <= 2^(n−1).

*Proof.* A_n² = nI, so the eigenvalues are ±√n, each with multiplicity 2^(n−1). If |H| = m > 2^(n−1), Cauchy interlacing gives λ_1(A_n[H]) >= λ_{1+2^n−m}(A_n) = √n. ∎

**Corollary 6.4 (proved).** Let S be a 193-vertex snake of Q9 and A ⊆ V(Q9) \ S. If S ∪ A induces a graph of maximum degree <= 3 with no 3-regular component, then |A| <= 63.

*Proof.*
- λ_max(A_n[H]) <= ρ(H) for the unsigned adjacency: x^T A_s x <= |x|^T A |x|.
- ρ(H) <= Δ(H), with equality only for a Δ-regular component (Perron–Frobenius).
- So λ_max(A_9[S ∪ A]) < 3 = √9. Apply Lemma 6.3. ∎

So a 192-edge snake would be **non-augmentable**: one could never attach 64 outside vertices keeping maximum degree <= 3 with no cubic component. A proof that every 193-snake admits such an augmentation would prove s(9) <= 191.

**Barrier.**
1. **Counting does not give it.**
   - Interior S-vertices accept at most one new neighbour, and an added vertex may have at most 3 neighbours in S ∪ A.
   - The exterior has 319 vertices and receives 9·193 − 2·192 = 1,353 incidences from S, an average S-degree of about 4.24 > 3.
   - So, as far as counting goes, no exterior vertex need be admissible.
2. **Q5 calibration** (`huang_slack.py`, evidence only, floating point). Every one of the 15,360 14-vertex snakes of Q5 has maximum augmentation exactly 2, with λ_max < √5. That is exactly Huang's slack. So at an existing extremal size the augmentation always saturates, and the signed spectrum carries no information beyond |H| <= 2^(n−1) there.
3. **What would be needed.** An exterior structure lemma guaranteeing 64 low-S-degree, pairwise sparse exterior vertices. S009's exterior profile classification is the natural source (its admissible profiles (2,0,1,0) etc. give S-degree information), but coupling it to Corollary 6.4 was not attempted in this session. Recorded for S031.

**The other candidate ingredients.**
- *S009-style weights on P:* not attempted.
- *Charge transfer between O-parities:* subsumed. It is a reformulation of the pair-counting test in Theorem 2.6, and Theorem 2.10 shows that every such counting refinement fails.

## 7. Red-team, corrections and pivots

- **CORRECTIONS (in-session, mathematics).**
  - *What went wrong.* The first form of the saturation hypothesis in `q5_residual.py` was "at most one odd vertex of degree <= 1". The w = e1 hand analysis found 4 cycle survivors, but the script found 6. A degree-0 odd vertex had been counted as one unit of defect.
  - *Correction.* The identity of Lemma 2.3 is weighted: an isolated vertex uses 2 units. Lemma 3.3 is stated and checked in the weighted form Σ(2 − deg) <= 1.
  - *Status.* With the weighted form, the script and the hand tree agree (8 / 0 / 4 survivors, all with cycles). Theorem 3.1 is unaffected; only the statement form changed.
- **Pivot (in-session).**
  - *First attempt.* The Q9 barrier was first stated conditionally: Λ8(k) >= 99 for k <= 12 would give R_9(1) = 198.
  - *Weakness found.* A sensitivity check showed that the floor up to k = 11 gives only 190 < 193. So the conditional version was fragile.
  - *Resolution.* The pivot to constructions (Lemma 2.9) made the barrier unconditional and stronger (224).
- **Red-team of Theorem 2.10.**
  - *Monotonicity* is by inspection of every test.
  - *The floors are genuine lower bounds:* every product object is built and verified as an induced LF in its cube.
  - *The split rule is a proved one-line lemma.*
  - *Literature k = 1 values are not needed* for n >= 7: the products-only variant gives the same R values.
- **Red-team of Theorem 4.2.**
  - Engine soundness and completeness hold on every Q5 class tested.
  - Every configuration family is generated from the hand lemmas, with symmetry reduction by an explicit group: the stabiliser of {x, y} for c = 2, and the group H of order 8 or 4 for the (2,2) families.
  - Orbit counting was not needed for soundness, since every configuration in each family is run.
- **Software history.**
  - The first engine had no-op cruft; it was rewritten before any certificate run.
  - Slow Python enumerations were replaced by S029's C enumerator.
  - Neither change affects results.

## 8. Verification inventory (`research/verification/s030/`)
`run_all.sh` rebuilds every log, deterministically, in about 20 minutes on one core (a full run took 19 min 22 s). `logs/SHA256SUMS` lists the checksums of all logs; a second full run reproduced the Q6 certificate trees byte for byte.

| script | lemma | log |
|---|---|---|
| `lf_proj_check.c` | Lemmas 2.1, 2.3 (Q3, Q4, Q5 with V >= 11) | `lf_proj_check.log` |
| `q5_residual.py` | Lemmas 3.3, 3.4; Theorem 3.1 cross-checks | `q5_residual.log` |
| `recursion.py` | Theorem 2.6 table | `recursion.log` |
| `recursion_barrier.py` | Theorem 2.8, per-c tables, conditional floor | `recursion_barrier.log` |
| `lf_constructions.py` | Lemma 2.9 (objects verified), Theorem 2.10 | `lf_constructions.log` |
| `engine_control.py` (+ S029 `lf_count.c`) | saturation engine soundness/completeness in Q5 | `engine_control.log` |
| `q6_c2.py`, `q6_c34.py` (+ `satengine.py`) | Theorem 4.2 certificate | `q6_c2_tree.txt`, `q6_c34_tree.txt`, `q6_certificate_summary.log` |
| `huang_slack.py` | Lemma 6.3 calibration (evidence only) | `huang_slack.log` |

Every computation is in Q3–Q5, on Q4/Q5 halves, or is the verification of an explicit object in Q6–Q9. There is no snake or coil search in any cube, and no SAT/ILP or stochastic search.

## 9. Status labels

**Proved by hand:**
- Lemmas 2.1, 2.3, 2.9, 3.3, 3.4, 6.3;
- Proposition 4.3;
- Corollary 6.4;
- Theorem 3.1;
- Propositions 5.1 and 6.1 (necessary conditions).

**Proved by exact arithmetic over proved lemmas:** Theorem 2.6 with its table, Corollary 2.7, Theorem 2.8, Theorem 2.10. These rest on explicit verified objects.

**Computer-assisted (Q5 level), validated by an independent control:** Theorem 4.2 (certificate).

**Computational evidence only:** the Q5 Huang-slack calibration.

**Not achieved:**
- a fully human Q6 proof;
- the Q7 rung;
- any Q9 exclusion.

**Conjectural or open:**
- the cause of the endpoint gain;
- the augmentation route for Q9;
- the exact Λ6(k) and Λ8(k) for small k.

## 10. Next

The full prompt is in `NEXT.md` (S031). Its principal outcomes:
- a human structure lemma for extremal Q5 halves, closing Q6 by hand;
- the c = 1 pair problem in Q6 for the Q7 rung, by hand, or by an owner-approved Q6 saturation run if the owner authorises it;
- coupling S009's exterior profiles to the Huang augmentation (Corollary 6.4) at Q9.

These are the three places where Theorem 2.10 says the needed structure must live.
