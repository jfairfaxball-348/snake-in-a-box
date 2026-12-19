# S032 — Operation Pick and Glue (19 December 2026)

Branch `claude/happy-hamilton-h8w4gd`, started from the S031 commit `99e1a24` (branch `claude/adoring-hypatia-1p8f5p`, fast-forwarded). The owner launched this session as "Run s033". No S032 existed on any branch, and `NEXT.md` on the S031 branch held the S032 prompt ("Operation Pick and Glue"). That prompt is what this session executes, and it is numbered S032 to match. The next prompt is S033.

This is the exact-value workstream, under the owner's S028 instruction:
- mathematics first;
- computation limited to verifying candidate objects, exact certificate arithmetic, and small exhaustive checks below the target cube or on bounded local configurations;
- no snake or coil search in any target cube.

`main`, `formal/`, `LICENSE`, the frozen S009 <=240 proof, its metadata and the Palomar package are untouched. S009 files were read only.

**Conventions.**
- Edge convention: a snake's length is its number of edges; a coil's length is its number of edges.
- Λ_n(k) counts **vertices**.
- Notation follows S030 §2 and S031:
  - halves F, G; crossings X = F ∩ G; glued P; O = Q_m \ (F ∪ G);
  - type = weight mod 2;
  - a **pick** of a crossing x is a P-neighbour of x (one in each half when x is interior).
- "Letter" means coordinate direction. The letter count c_b is the number of b-edges, which equals the number of crossings when projecting along b.

## 0. Outcome

| Result | Status |
|---|---|
| **Letter-once lemma** (Theorem 1.1): every 14-vertex Q5 snake has a letter used exactly once | **Proved by hand** (two cases: a 6-cycle bichromatic count for opposite-type crossings, a 10-path list for same-type crossings). Brute-force cross-check: 48 and 32 labelled solutions, matching the hand lists. |
| **Computer-free classification of the 14-vertex Q5 snakes** (Corollary 1.6): 4 classes, letter counts (1,2,3,3,4), single-use letter in the middle | **Proved by hand** (Theorem 1.1 + S031 Theorem 1.3). S031 Lemma 1.2 is now human. |
| Q6 c = 3 structure (Proposition 2.1): every degree-exact F-side is one of two families; all 24 LF pairs have the same inner pair ("partner rule"), hence glue to a cycle plus a path | **Computer-assisted** (Q5, 120 F-sides, 24 pairs). A hand proof of the partner rule is the precise remaining target. |
| Q6 c = 4 | **Unchanged** (S030 certificate, S031 engine v2). New, proved: if every letter count is >= 4, the counts are (4,4,4,4,4,7), (4,4,4,4,5,6) or (4,4,4,5,5,5) for snakes, and (4,4,4,4,4,8) or (4,4,4,4,6,6) for coils (Observation 2.2). |
| **s(6) <= 26, c(6) <= 26** (Theorem 2.3) | Human for c <= 2 and for the Q5 inputs. c = 3: hand lemma plus 24 labellings. c = 4: computer-assisted. **Not yet fully human.** |
| **Q7 free-O = 0 classification** (Proposition 3.1): in Q7 (51 edges), a free count of 0 needs c >= 4; for c = 4 with interior crossings it forces two crossings of each type with pairwise disjoint O-neighbourhoods (same-type distance >= 4), giving 6 placements up to Aut(Q6), each with \|W\| = 36 | **Proved** (counting). The orbit count is a bounded Q6 placement check (0.4 s). |
| Q7 c = 1 | **Not proved.** A joint coordinate with c_F + c_G <= 8 exists (pigeonhole), and that does not close. No computation run. |
| **Huang-square load calculus** (§4): row-sum identity 1ᵀM1 = Σ deg² − 8□, the Rayleigh budget, exact singleton loads, a weighted certificate for isolated additions of S-degree <= 4, clean ladders (all rows <= 5), and the S009 moment-blindness population | **Proved** (exhaustive checks of every formula in Q3–Q5 and on Q5 snakes placed in Q7). The spectral table for one addition is floating-point evidence. |
| **Exact limitations for Theorem S031-4.6** (Corollary 4.6, Proposition 4.9) | **Proved.** (i) Isolated additions cannot reach 64: packing forces all but one of them to be pendant at spacing exactly 3, which is S031's case. (ii) The S009 aggregate moment identities at s = 193 are satisfied by a population with **no exterior vertex of S-degree <= 2**, so moments alone cannot supply low-load vertices. |
| New route identified: **clean ladders** (Proposition 4.8): a translate of an S-segment by an unused letter, with every rung of S-degree 1, keeps every row <= 5 at any length | **Proved.** This removes the packing barrier (rungs at spacing 1, not 3). Whether 193-vertex Q9 snakes contain enough clean, or nearly clean, rungs is the S033 question. |

The repository bound is unchanged: 191 <= s(9) <= 240. No new record is claimed.

**Main findings.**
1. The last computer step in the Q5 snake classification is gone. A short structural argument (a 6-cycle is forced into P, and its bichromatic edges are counted) shows that every 14-vertex Q5 snake has a letter used once. With S031 Theorem 1.3, the 4-orbit classification is now entirely human.
2. At Q9, the Huang-square criterion now has an exact local calculus. That calculus shows *why* S031's exterior-packing route was stuck. With isolated additions it is packing-limited, and with aggregate moments it is blind. It also exhibits the structure that escapes both limits: ladders (translates of snake segments), whose rows stay at 5.

## 1. Q5: the letter-once lemma by hand

### Theorem 1.1 (letter-once; proved by hand)
Every 14-vertex snake (13 edges) of Q5 has a letter used exactly once.

*Reduction.* Suppose all five letter counts are >= 2. They sum to 13, so not all are >= 3: some letter b has c_b = 2. Project along b to Q4 (m = 4). Then:
- P is a 12-vertex path: the snake runs F → G → F, so H_end := F has two components (one containing each crossing) and H_mid := G is a single path joining the crossings x and y;
- |F| + |G| = 14 and |O| = 4;
- P is balanced (6 even, 6 odd), so |O^even| = |O^odd| = 2.

### Lemma 1.2 (crossings; proved)
Both crossings are interior to P, and each has exactly one F-neighbour, one G-neighbour and two O-neighbours. Either
- **(B)** x and y have opposite types, d(x, y) = 3 and O = N_O(x) ∪ N_O(y); or
- **(A)** x and y have the same type, d(x, y) = 2, and their two common neighbours o, o' form N_O(x) = N_O(y).

*Proof.*
- A Q4-neighbour v of a crossing x is in at most one half: if v ∈ F ∩ G, then x, v, v|b, x|b is a 4-cycle of the snake.
- If v ∈ F, then v is x's snake neighbour in layer 0, so x has at most one F-neighbour, and likewise at most one G-neighbour.
- Hence x has at least 2 O-neighbours, all of the opposite type. Since |O^τ| = 2, it has exactly 2. So x has F- and G-degree exactly 1 and is interior. The same holds for y.
- Opposite types: N_O(x) and N_O(y) are disjoint 2-sets, so together they are all of O. Also d(x, y) ≠ 1, since an edge xy would lie in both halves and give a 4-cycle. So d(x, y) = 3.
- Same type: N_O(x) = N_O(y) = O^{1−type}. Two vertices with two common neighbours are at distance 2. ∎

### 1.1 Case B (opposite types)
Take x = 0000 and y = 1110 (coordinates written left to right as 1..4). Name:
- N(x) = {e1, e2, e3, e4} (the unit vectors);
- N(y) = {f1 = 0110, f2 = 1010, f3 = 1100, f4 = 1111}.

Then W := Q4 \ (N[x] ∪ N[y]) is the 6-cycle

w1 = 1001, w2 = 1101, w3 = 0101, w4 = 0111, w5 = 0011, w6 = 1011.

The even vertices are w1, w3, w5, with N(w_{2i−1}) ∩ N(x) = {e_i, e4}. The odd vertices are w2, w4, w6, with N(w2) ∩ N(y) = {f3, f4}, N(w4) ∩ N(y) = {f1, f4} and N(w6) ∩ N(y) = {f2, f4}.

The e–f edges are e1f2, e1f3, e2f1, e2f3, e3f1 and e3f2. Neither e4 nor f4 has any.

By Lemma 1.2, O ⊆ N(x) ∪ N(y). So **W ⊆ P \ X**, and P \ X consists of W and the four picks (2 + 4 + 6 = 12).

**Step 1 (counting).**
- Let a be the number of bichromatic edges of W (ends in different halves).
- Let ε_W and ε_π be the numbers of P-ends in W and among the picks; ε_W + ε_π = 2, since both P-ends are non-crossings.
- Let e_pp be the number of same-half pick–pick edges.
- Same-half degree sum over W: 12 − ε_W = 2(6 − a) + e_s(W, π), where e_s(W, π) counts same-half W–pick edges.
- Each pick has same-half degree 2 (1 at a P-end), and one of its same-half neighbours is its crossing. So 4 − ε_π = e_s(W, π) + 2e_pp.
- Hence **2a = 4 + ε_W − ε_π − 2e_pp**.
- A cycle has an even number of colour changes, and a = 0 would put a 6-cycle inside a forest. So a ∈ {2, 4, 6}, and the identity gives a <= 3. Hence **a = 2**.

**Step 2 (e_pp = 0).**
- A same-half pick–pick edge in F joins x's component to y's component. That is impossible.
- One in G (between the G-picks g, g') makes the G-path x g g' y. Then W ⊆ F, so a = 0. Contradiction.
- So e_pp = 0, and by Step 1, ε_W = ε_π = 1.

**Step 3 (shape).**
- W splits into a G-arc A and an F-arc B, both non-empty.
- G = x p A p' y, where p and p' are the G-picks of x and y, adjacent to the two ends of A.
- One P-end is a pick. By the symmetry translation-by-y, which swaps x and y, it is x's F-pick q. So x's F-component is {q, x}, and y's is y q' B, with B ending at the W-end of P.
- The snake is therefore **q x | x' p A p' y' | y q' B** (primes mark layer 1).
- p is odd, so A's end at p is even; p' is even, so A's other end is odd. Hence |A| is even, |A| ∈ {2, 4}.
- The remaining symmetry S3 on coordinates 1–3 acts on W as the type-preserving D3, which is transitive on the six edges of W.

**Step 4 (|A| = 2).** WLOG A = {w1, w2}, so B = w3 w4 w5 w6 with P-end w3, and q' is attached at w6.
- w3 has F-degree 1, so e2, e4 ∉ F.
- w4 has F-neighbours w3 and w5, so f1, f4 ∉ F.
- w5 likewise forces e3 ∉ F.
- q' ∈ N(w6) ∩ N(y) \ {f4} = {f2}.
- q ∈ N(x) \ {e2, e3, e4} = {e1}.
- But e1 ~ f2, an F-edge joining the two F-components. Contradiction.

**Step 5 (|A| = 4).** WLOG B = {w1, w2}, with P-end w1 and q' attached at w2, so A = w3 w4 w5 w6.
- In G: w4 forces f4 ∉ G, so p' = f2. w5 forces e3, e4 ∉ G, so p = e2.
- In F: w1 has F-degree 1, so e1, e4 ∉ F. Hence q = e3 and q' ∈ {f3, f4}.
- Every non-edge checks, so there are exactly two snakes:
  - e3 x x' e2' w3' w4' w5' w6' f2' y' y f3 w2 w1, with word 3 5 2 4 3 2 1 4 2 5 3 4 2;
  - the same with f4 for f3, with word 3 5 2 4 3 2 1 4 2 5 4 3 2.
- **Letter 1 is used once** in both, contradicting the assumption. ∎(B)

### 1.2 Case A (same type)
Take x = 0000, y = 1100, o = 1000, o' = 0100. Use the S030 §3 names:
- a = 0010, b = 0001 (x's picks);
- p1 = 1110, p2 = 1101 (y's picks);
- p3 = 1011, p4 = 0111;
- e1 = 1010, e2 = 0110, e3 = 1001, e4 = 0101, e5 = 0011, e6 = 1111.

Adjacency of the odd vertices:
- a: x, e1, e2, e5;
- b: x, e3, e4, e5;
- p1: y, e1, e2, e6;
- p2: y, e3, e4, e6;
- p3: e1, e3, e5, e6;
- p4: e2, e4, e5, e6.

O^odd = {o, o'}, so every other odd vertex lies in P. O^even is two of e1..e6.

Symmetries fixing x, y and {o, o'}:
- 3↔4 swaps a↔b, p1↔p2, e1↔e3 and e2↔e4, and fixes p3, p4, e5, e6;
- 1↔2 swaps o↔o', e1↔e2, e3↔e4 and p3↔p4, and fixes a, b, p1, p2, e5, e6.

By 3↔4, WLOG a ∈ G, so a is x's G-pick and b is x's F-pick.

### Lemma 1.3 (sizes; proved)
|G| = |F| = 7.

*Proof.*
- G is a path from x to y, both even, so |G| is odd.
- |G| = 3 would need a common neighbour of x and y in P, but o, o' ∈ O. And |G| <= 8 (s(4) = 7). So |G| ∈ {5, 7}.
- Suppose G = x g1 g2 g3 y, so g1 = a. Then g2 ∈ {e1, e2, e5} must be adjacent to g3 ∈ {p1, p2}, which forces g2 ∈ {e1, e2} and g3 = p1. By 1↔2, g2 = e1.
- Then F contains the odd vertices b, p2, p3, p4. Each has F-degree 2, except the one odd P-end (P's ends have opposite types), which has F-degree 1.
- F also contains exactly 3 of the remaining even vertices E ⊆ {e2, ..., e6}. Their required numbers of E-neighbours are: b in {e3,e4,e5}: 1 or 0; p2 in {e3,e4,e6}: 1 or 0; p3 in {e3,e5,e6}: 2 or 1; p4 in {e2,e4,e5,e6}: 2 or 1.
- For each of the 10 choices of E, some odd vertex exceeds its maximum:

  | E | violation |
  |---|---|
  | e2e3e4, e2e3e5, e2e4e5, e3e4e5, e3e4e6, e3e5e6, e4e5e6 | b has 2 or 3 |
  | e2e3e6, e2e4e6 | p2 has 2 |
  | e2e5e6 | p4 has 3 |

  Contradiction. ∎

*The middle path.* G = x g1 g2 g3 g4 g5 y with g1 = a.
- g5 ∈ {p1, p2}, g2 and g4 are even, and g3 ∈ {p3, p4} (a or b, and p1 or p2, at g3 would create a chord to x or y).
- By bipartiteness, the only non-edges to check are a ≁ g4 and g2 ≁ g5.
- This leaves exactly **10 paths** (Table 1.4). By 1↔2 (which fixes a, p1, p2), take g3 = p3, leaving five:

| | path | completions |
|---|---|---|
| P1 | x a e1 p3 e3 p2 y | 0 |
| P2 | x a e1 p3 e6 p2 y | 1 |
| P3 | x a e5 p3 e3 p2 y | 1 |
| P4 | x a e5 p3 e6 p1 y | 0 |
| P5 | x a e5 p3 e6 p2 y | 2 |

*The end half.*
- F = {x, y, b, p', p4} ∪ E, where p' ∈ {p1, p2} \ {g5}, and E is 2 of the 4 even vertices R outside G.
- F must be an induced LF with 7 vertices and 2 components, separating x from y.
- Its edges are x–b, y–p' and exactly **three odd–E edges**. Every glued pair is then automatically a snake: C_x – x – G – y – C_y.

For each path (with the number of odd F-neighbours of each vertex of R in brackets):
- **P1:** R = {e2, e4, e5, e6}. p4 is adjacent to all of R (2 edges), and b, p1 split R as {e4, e5} | {e2, e6} (2 more edges). So there are 4 ≠ 3 edges. Dies.
- **P2:** R = {e2 (2), e3 (1), e4 (2), e5 (2)}. The sum-3 pairs are e2e3, e3e4 and e3e5. The last two give b degree 3. e2e3 gives F = e3 b x | y p1 e2 p4. Snake: e3 b x x' a' e1' p3' e6' p2' y' y p1 e2 p4, word 1 4 5 3 1 4 2 3 4 5 3 1 4. **Letter 2 once.**
- **P3:** R = {e1 (1), e2 (2), e4 (2), e6 (2)}. e1e2 and e1e6 give p1 degree 3. e1e4 gives F = e1 p1 y | x b e4 p4. Snake: e1 p1 y y' p2' e3' p3' e5' a' x' x b e4 p4, word 2 3 5 4 2 3 1 4 3 5 4 2 3. **Letter 1 once.**
- **P4:** R = {e1 (0), e2 (1), e3 (2), e4 (3)}. Both sum-3 pairs (e1e4 and e2e3) join x to y through b–e–p2. Dies.
- **P5:** R = {e1 (1), e2 (2), e3 (1), e4 (2)}.
  - e1e2 gives p1 degree 3, and e3e4 gives b degree 3.
  - e1e4 gives F = e1 p1 y | x b e4 p4, word 2 3 5 4 3 2 1 4 3 5 4 2 3. **Letter 1 once.**
  - e2e3 gives F = e3 b x | y p1 e2 p4, word 1 4 5 3 4 1 2 3 4 5 3 1 4. **Letter 2 once.**

Every completion has a letter used once, contradicting the assumption. ∎(A) This completes the proof of Theorem 1.1. ∎

*Table 1.4* (all 10 middle paths with g1 = a): x a e1 p3 {e3, e6} p2 y; x a e2 p4 {e4, e6} p2 y; x a e5 p3 e3 p2 y; x a e5 p3 e6 {p1, p2} y; x a e5 p4 e4 p2 y; x a e5 p4 e6 {p1, p2} y.

### Remark 1.5
Lemmas 1.2–1.3 and the two case lists do not use the hypothesis "all counts >= 2" until the last line. So they describe every 14-vertex Q5 snake projected along a letter used twice: case B gives segment sizes (2,8,4) and case A gives (3,7,4). This agrees with S031's c = 2 data (two classes of each size).

### Corollary 1.6 (computer-free classification; proved by hand)
Every 14-vertex snake of Q5 is equivalent to one of the four snakes of S031 Theorem 1.3 (Theorem 1.1 supplies the single-use letter that Theorem 1.3 assumes). Every one has:
- letter counts (1,2,3,3,4) (read off the four explicit snakes);
- its single-use letter at the middle (7th) edge, since |F| = |G| = 7.

So S031 Lemma 1.2, and S029's classification up to symmetry (at most four classes, with explicit representatives), are now **proved by hand**. That the four representatives are pairwise inequivalent, and that each orbit has 3,840 labelled snakes, remains S029/S031 computer data.

*Checks* (`letter_once.py`, brute force over all F/G/O labellings of Q4 \ {x, y}):
- **Case B:** 48 labelled solutions, all with segment sizes (2,8,4), a = 2, one pick end, one W end and |A| = 4. Normalised, they give exactly the two hand snakes and their layer swaps.
- **Case A:** 32 labelled solutions, all (3,7,4). The induced 7-vertex x–y paths through a that avoid o and o' number exactly 10, equal to Table 1.4. The normalised list gives 4 completions × 2 layer labellings.
- Every solution has a single-use letter.
- Independently, the S029 list gives letter counts (1,2,3,3,4) for all 15,360 snakes.

## 2. Q6 (Task 2)

### Proposition 2.1 (c = 3 structure; computer-assisted, `c3_structure.py`)
Use the setting of S031 Propositions 2.5–2.6: K is the 3-cube on coordinates 1–3, X = {110, 101, 011}|00, O^odd = K^odd, the picks are x|10 and x|01, and odd half-vertices have own-half degree exactly 2. Let a pick pattern assign each crossing its F-pick direction.
- Only the six **mixed** patterns occur. In each, call the crossing whose direction differs the **singleton s**.
- Each half (14 vertices, 2 components) has an *inner* path joining two crossings and an *end* component containing the third. The degree-exact LF F-sides number 120, in two families:
  - **family I** (24): components 3 + 11, the end component is s–pick–end, and the inner path joins the two non-singletons;
  - **family II** (96): components 7 + 7, and the inner path contains s.
- The compatible (F, G) pairs number 24. All are **II/II with the same partner of s** (the same inner pair). Gluing two inner paths with the same ends gives a cycle, so all 24 glue to a cycle plus a path.

*Hand target ("partner rule").*
1. A family-I side has no compatible partner.
2. In a II/II pair, the G-side's partner of s equals the F-side's.

Either statement, with S031 Proposition 2.5, would make c = 3 human. S031's refuted guess ("equal pick direction") is replaced by this correct invariant.

*Tried this session.* A propagation tree for pattern (0,0,1) reached 4 complete assignments, all glue failures. Its depth (about 20 forced steps per branch) is not hand-sized, and it is not written up as a proof.

### 2.2 c = 4
- S031 §2.7 already showed that Lemma W alone does not close (4,0), (3,1) or (2,2). No hand closure was found this session.
- **Observation 2.2 (proved).** Suppose a 27-edge snake of Q6 has every letter count >= 4 (that is, c_min = 4, after c <= 3 is excluded). Then the six counts sum to 27, so they are (4,4,4,4,4,7), (4,4,4,4,5,6) or (4,4,4,5,5,5). For a 28-coil all counts are even, so they are (4,4,4,4,4,8) or (4,4,4,4,6,6).
- In every case **at least three letters have c = 4**, so a proof may choose among at least three c = 4 projections of the same snake. No relation between the crossing patterns of different coordinates was found, so this is recorded as a lever for S033, not a result.
- The residual is unchanged: the S030 certificate, re-run with S031 engine v2.

### Theorem 2.3 (Q6 rung status)
s(6) <= 26 and c(6) <= 26.
- c_min <= 2: **human** (S029, S030, S031 Theorem 2.4).
- The Q5 inputs are human: Λ5(1..3) by S030 Theorem 3.1, and the 14-vertex classification now by Corollary 1.6.
- c_min = 3: **hand lemma plus 24-labelling check** (S031 Propositions 2.5–2.6). The structure is identified in Proposition 2.1.
- c_min = 4: **computer-assisted at the Q5 level.**

## 3. Q7 (Task 3)

### Proposition 3.1 (Q7 free-O = 0 classification; proved, `q7_free0.py`)
Let S be a 52-vertex snake (51 edges) of Q7, and project along a letter b with c crossings, 2 <= c <= 7. (Some letter has c <= 7, since 51/7 < 8.) Then:
- |P| = 52 − c and |O| = 12 + c;
- an interior crossing has exactly 4 O-neighbours, and one at an end of P has 5, all of the opposite type;
- the free count is |O| − |N_O(X)|.

Results:
1. c = 2, 3: the free count is >= 1 for every type split, including end crossings.
2. c = 4: a free count of 0 forces two crossings of each type. With all crossings interior, the forced overlap is 0: crossings of the same type have disjoint O-neighbourhoods, hence are at distance >= 4. With end crossings, the overlap is 1 or 2 in the corresponding type class.
3. Distance-2 rule: two same-type crossings at distance 2 always share an O-vertex. If both common neighbours v, v' lay in P, each would be a pick of both crossings, in different halves, and the lift would contain the 6-cycle x v x' x'|b v'|b x|b.
4. The full type-split and overlap table for c = 5, 6, 7 is in the log. Interior examples: c = 5 has split (3,2) with overlap (0,3); c = 6 has (3,3) with (3,3); c = 7 has (3,4) with (7,2), or (4,3) with (3,6).
5. c = 4, interior, free 0: the placements number **6 up to Aut(Q6)** (pairwise distance patterns 333344 (two orbits), 333445, 333346, 333366 and 334455), each with |W| = |Q6 \ N[X]| = 36 = 52 − 4c. All 24 O-neighbours are distinct, so O = N_O(X) and W ⊆ P.

*Reading.* Q7 does have W-rigid cases, only at c >= 4 and with a 36-vertex W against Q6's 20. A Lemma-W analogue needs a structure theorem for splits of these six 36-vertex graphs into F_W and G_W with the pick constraints. Brute force over 2^36 is far beyond the owner's limits and was not attempted. The structure analysis is an S033 task.

### 3.2 Q7 c = 1 (Task 3(b)): not achieved
- F and G are Q6 snakes with 25–27 vertices sharing the end x, and e(F) + e(G) = 50.
- By pigeonhole over the 6 letters of Q6, some letter b' has c_F(b') + c_G(b') <= 8.
- S031's side observation (evidence) gives c_b >= 2 in every coordinate for a 27-vertex half; nothing comparable is known for 25 or 26 vertices. Either way, the joint projection has c_F + c_G <= 8, and each half then needs the Q6 theory at c >= 2 *for near-extremal, not extremal, snakes*, simultaneously for both halves. That theory does not exist even for extremal Q6 snakes at c = 3, 4 (Theorem 2.3).
- **Barrier:** the c = 1 route at Q7 is blocked behind the Q6 c >= 3 hand theory. No computation was run, and no new approval request is made; the S031 §3.3 request stands, still not recommended.

## 4. Q9: load calculus for the Huang-square criterion (Tasks 4–5)

Notation: H ⊆ V(Q_n) and M_H = D_H + A(Γ_H), where Γ_H joins the distance-2 pairs with exactly one common neighbour in H (S031 Theorem 4.2). If |H| > 2^(n−1), then ρ(M_H) >= n. For a snake S and an exterior vertex a:
- σ(a) = |N_S(a)| (S009's r is the exterior degree, so σ = 9 − r);
- e(a) is the number of S-endpoints adjacent to a;
- q(a) is the number of pairs of S-neighbours of a at path distance 2 (squares a, s_i, s_{i+1}, s_{i+2});
- two S-neighbours of a are at even path distance, since they are at Q-distance 2.

### Lemma 4.1 (row-sum identity; proved)
1ᵀ M_H 1 = Σ_{v∈H} deg_H(v)² − 8 □(H), where □(H) is the number of 4-cycles of Q_n inside H.

*Proof.* Count cherries u–v–w (v ∈ H, and u, w ∈ H distinct neighbours of v): there are Σ_v C(deg v, 2). An open pair is counted once. A closed pair is counted twice, and the closed pairs are exactly the diagonals of the squares in H, two per square. So |Γ_H| = Σ C(deg, 2) − 4□. Then 1ᵀM1 = Σ deg + 2|Γ_H|. ∎ (Checked on all 65,792 subsets of Q3 and Q4.)

### Corollary 4.2 (Rayleigh budget; proved)
If ρ(M_H) < n, then Σ deg_H² − 8□(H) < n|H|.

For a 193-vertex snake S of Q9 and an exterior set A with pairwise distances >= 3:
- the S-neighbourhoods of distinct a are disjoint;
- every square of S ∪ A contains at most one A-vertex;
- so the additions contribute independently, with **cost(a) = σ² + 5σ − 2e − 8q**.

Since Σ_S deg² = 766 and 9 · 257 = 2313, any A of size 64 that could certify ρ < 9 needs Σ_a cost(a) < 1547, an **average below 24.17**. For instance, with e = 0, a vertex with σ = 4 and q <= 1 costs >= 28, and one with σ = 5 and q <= 2 costs >= 34. This is a necessary filter for any certificate-based packing lemma.

### Proposition 4.3 (singleton loads; proved, checked exhaustively)
Let A = {a}. Then:
- row(a) = 3σ − e − 2q;
- for an S-neighbour u of a with u ± 2 on S, row(u) = 4 + σ − 2q_u, where q_u is the number of S-neighbours of a at path distance 2 from u;
- a path-neighbour of an S-neighbour has row 4 + [its pair with a is open] <= 5;
- every other row is <= 4.

*Proof.*
- Γ(a) consists of the path-neighbours of S-neighbours of a. There are 2σ − e such incidences, and each path-distance-2 pair of S-neighbours has its middle vertex counted twice, as a closed pair. That removes 2q.
- For u: deg_H(u) = 3. Γ(u) is {u−2, u+2} together with N_S(a) \ {u}, except that each pair at path distance 2 is closed and removed from both lists.
- The remaining rows follow similarly.
- Check: every exterior vertex of every 14-vertex Q5 snake (276,480 cases), 0 violations. ∎

### Corollary 4.4 (unit-weight admissibility)
With unit weights, one interior addition (e = 0) keeps all rows <= 8 exactly when:

| σ | condition |
|---|---|
| <= 2 | always |
| 3 | q >= 1 |
| 4 | q >= 2 (or q = 1 with e = 2) |
| 5 | q >= 4, and q_u >= 1 at every S-neighbour |
| 6 | q = 5 |
| >= 7 | never |

This refines the reading of S031 Proposition 4.7, which called σ = 4 "borderline". That was a unit-weight statement; see Theorem 4.5.

### Theorem 4.5 (weighted isolated augmentation; proved by hand)
Let S be a snake of Q9 and A a set of exterior vertices such that:
- (i) σ(a) <= 4 for every a ∈ A;
- (ii) d(a, a') >= 3 for a ≠ a';
- (iii) S-neighbours of distinct elements of A are at path distance >= 3.

With weights 1 on S and 2 on A, every row ratio (M w)_v / w_v is <= 8. Hence ρ(M_{S∪A}) <= 8 < 9, and |S| + |A| <= 256.

*Proof.*
- (Mw)_a / 2 = (2σ + 2σ − e − 2q) / 2 <= 2σ <= 8. Γ(a) contains no A-vertex, by (ii).
- At an S-neighbour u of a: no A-vertex is in Γ(u). Its common neighbour would be a path-neighbour of u attached to another a', excluded by (iii), or a, excluded by (ii). So the row is 4 + σ − 2q_u <= 8. At S-endpoints the row is smaller.
- At a path-neighbour w of an S-neighbour: deg_H(w) = 2, and Γ(w) holds at most two S-vertices and at most one A-vertex (by (iii)), of weight 2. So the row is <= 6.
- Every other S-row is <= 4.
- Weighted Gershgorin (Collatz–Wielandt) gives ρ <= 8, and S031 Theorem 4.2 gives the cardinality bound. ∎

The general form for n >= 7 is σ <= min((n−1)/2, n−5). Exact integer check: every even-gap pattern (gaps <= 8, σ <= 4) on the abstract local model has maximum ratio 8.

### Corollary 4.6 (packing barrier for isolated additions; proved)
- Under (iii), the closed path-neighbourhoods N_S[N_S(a)] are pairwise disjoint, and each has >= 2σ(a) + 1 vertices, less at most one per S-endpoint.
- So Σ_a (2σ(a) + 1) <= |S| + 2.
- For |S| = 193 and |A| = 64, this forces Σ_a (σ(a) − 1) <= 1. So **all but at most one element of A are pendant (σ = 1), spaced exactly 3 apart.**
- Hence Theorem 4.5 adds nothing to S031 Proposition 4.5 towards the 64-target. **Isolated additions cannot prove s(9) <= 191.** Any successful packing lemma must use interacting additions.

### Proposition 4.7 (one addition, spectral; floating-point evidence)
In the abstract local model (a long path, one added vertex, all even-gap patterns with gaps <= 8), the largest ρ(M) by σ is:

| σ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| max ρ(M) | 4.236 | 5.035 | 5.877 | 6.745 | 7.642 | 8.561 | 9.497 |

So a suitable non-uniform weighting could admit isolated σ = 5, 6 vertices, and σ = 7 can fail. The margin at σ = 6 is 0.44. This is evidence only, not used in any proof.

### Proposition 4.8 (clean ladders; proved)
Let s_i … s_j be a segment of a snake S of Q_n, and e a letter not used by any edge incident to the segment. Then t_k := s_k + e is exterior for i <= k <= j (S is induced), and t_i … t_j is a path. Call the ladder **clean** if every rung t_k has exactly one S-neighbour, namely s_k.

For a clean ladder L:
- every row of M on S ∪ L is <= 5:
  - interior rungs and their s_k have row 3 + 2 (the pairs (t_k, s_{k±1}) are closed);
  - the end rungs have row 4;
  - s_{i−1} and s_{j+1} have row 5;
- its Rayleigh cost is 6 per interior rung;
- families of clean ladders that satisfy (ii) and (iii) between different ladders keep all rows <= 5.

Hence, for n >= 6:
- **|S| + Σ |L| <= 2^(n−1)** for any such family;
- a 193-vertex Q9 snake has **no** such family with >= 64 rungs.

*Proof.* As in Proposition 4.3: a pair (t_k, s_{k+1}) has common neighbours s_k and t_{k+1}, both in H. Cleanness excludes every other A–S incidence, and the distinct letters of the segment's edges exclude other closures. ∎

*Check:* every clean ladder on the first 300 Q5 snakes placed in Q7 (63,305 ladders, up to 14 rungs) has maximum row exactly 5.

*Why this matters.* Rungs sit at path spacing 1, not 3, so the packing barrier of Corollary 4.6 does not apply. One ladder of 64 rungs uses 64 of the 193 path vertices. The obstruction moves entirely to **cleanness**: whether near-extremal snakes have long segments whose translates have few extra S-neighbours. A weighted version tolerating rungs with σ = 2–4 is the natural S033 target.

### Proposition 4.9 (S009 moment blindness; proved, exact)
At s = 193, the pooled S009 identities (S009 line 9, with σ = 9 − r) are:

|T| = 319, Σσ = 7s + 2 = 1353, Σe = 16, Σq = s − 2 = 191, Σ C(σ,2) = 57s − 9202 + 2F, Σt = 4F, ΣM = 3076 − 12s = 760,

where F is the number of all-T squares. These are satisfied by the population

**n₃ = 1, n₄ = 240, n₅ = 78, F = 212.**

- The q, e and t sums fit under the pointwise caps (q <= σ − 1, e <= 2, t <= (r−2)(r−3) <= C(r,2)).
- A parity-class split exists: class A has 159 vertices {4: 123, 5: 36}; class B has 160 vertices {3: 1, 4: 117, 5: 42}. The class sums are 672 and 681, all 16 endpoint incidences go to B, and the q sums are 95 and 96.
- {3,4,5}-populations exist exactly for 212 <= F <= 272.

So **the S009 moment layer is consistent with no exterior vertex of S-degree <= 2**. It is also consistent with no unit-admissible vertex: put the q-mass on σ = 4 vertices with q = 1. Hence moment identities alone cannot supply S031 Theorem 4.6's 64 vertices.

*Limitation of the limitation.* S009's per-profile inequality has an antisymmetric edge term w(r, k) over the degree multiset K of exterior neighbours, and S009 also uses port consistency. These were **not** evaluated on this population, and the population is not claimed to be realisable.

### 4.10 What is proved about 192-edge Q9 snakes
Let S be a 193-vertex snake of Q9. In addition to S031 Theorem 4.6:
- (a) no 64-set of exterior vertices satisfying Theorem 4.5 (i)–(iii) exists. By Corollary 4.6, such a set would be essentially pendant anyway;
- (b) no family of clean ladders (Proposition 4.8) with >= 64 rungs exists;
- (c) any exterior 64-set certifying ρ < 9 has average Rayleigh cost < 24.17 (Corollary 4.2);
- (d) the S009 moment layer forces no vertex of S-degree <= 2 (Proposition 4.9).

All four are necessary conditions. **None closes.** s(9) <= 191 would follow from any lemma producing, in every 193-vertex snake, 64 exterior vertices with a ρ < 9 certificate. The most promising form is a **near-clean ladder lemma**.

**Calibration that needs owner approval (not run).** "Huang saturation": on the known 192-vertex snakes (191 edges), any certified augmentation has size <= 64. A proposed local lemma must therefore give <= 64 on them, and should come close for the route to be tight. Testing this requires downloading the published 191-edge witnesses, which is an external data bank (AGENTS.md S027). **Owner approval is requested**; nothing was downloaded.

## 5. Prior art and listings

**Searches** (standard web search, 19 December 2026):
- 191 remains the best known Q9 snake (Orland et al., arXiv 2607.15270; the Wikipedia table).
- Secondary sources describe the determination of s(6) = 26 as a computer search (Davies 1965 is cited; Östergård–Pettersson 2015 is the modern exhaustive confirmation). The originals were **not read**.
- No hand proof of s(6) = 26 and no hand classification of the 14-vertex Q5 snakes was found. Theorem 1.1 and Corollary 1.6 are therefore claimed as *new proofs of known facts*, not as new values and not as an established first discovery.
- No statement of the Huang-square criterion, its row-sum identity (Lemma 4.1) or the ladder bound (Proposition 4.8) was found. Lemma 4.1 is a standard cherry count, and the criterion may be folklore. **Not claimed novel.**
- New title seen and **not read**: "Linear Programming Upper Bounds for the Coil-in-the-Box Problem" (arXiv 2610.36461). It is relevant to coil upper bounds and should be read in S033.
- Leaps in Bounds and minortriad were not re-fetched. S031's refresh of 19 December 2026 (191–247; snake 191, coil 192) stands.

**Sources:**
- https://arxiv.org/pdf/2607.15270
- https://en.wikipedia.org/wiki/Snake-in-the-box
- https://arxiv.org/pdf/1603.05119
- https://arxiv.org/pdf/2202.01280
- https://arxiv.org/abs/1907.00847v2
- https://arxiv.org/pdf/2610.36461 (title only)

## 6. Red-team, corrections and pivots

- **Correction (in-session, mathematics).**
  - *What went wrong.* The first derivation of row(a) counted the S–S pairs (u, u') among a's S-neighbours inside Γ(a), giving 4σ − ….
  - *Correction.* Those pairs lie in the S-rows, so row(a) = 3σ − e − 2q. Verified exhaustively (Proposition 4.3) before write-up.
- **Correction (in-session, scratch script).**
  - *What went wrong.* The first local spectral table allowed odd gaps between S-neighbours of a.
  - *Correction.* Odd gaps are impossible, since two S-neighbours of a are at Q-distance 2 and hence at even path distance. Restricted to even gaps; the table in Proposition 4.7 is the corrected one.
- **Correction (in-session, scope).**
  - *What went wrong.* The first version of `q7_free0.py` assumed all crossings interior.
  - *Correction.* Crossings at P-ends (5 O-neighbours) were added. The c = 2, 3 impossibility is unchanged, and the c = 4 interior classification is unchanged. End-crossing variants are listed with their forced overlaps. The distance-2 argument was also corrected in wording: the contradiction is a 6-cycle in the lift, not a 4-cycle in P (P is not induced in Q_m).
- **Clarification of S031 Proposition 4.7.** "S-degree-4 vertices are borderline against the threshold 8" is correct for unit weights only. With weights (1, 2) every isolated σ <= 4 addition is admissible (Theorem 4.5), and spectrally σ <= 6 is (evidence). The S031 barrier conclusion stands, in sharper form (Corollary 4.6).
- **Refuted/stalled routes.**
  - *A hand propagation tree for c = 3.* Correct but too deep (§2.1); replaced by the partner-rule target.
  - *Isolated additions at Q9.* Packing-limited (Corollary 4.6).
  - *Moments only.* Blind (Proposition 4.9).
- **No circularity.**
  - Theorem 1.1 uses only Q4 facts (s(4) = 7, bipartiteness, adjacency) and the definition of a snake.
  - Lemma 1.3 uses s(4) = 7, which is classical and human.
  - No step uses s(5), s(6), s(7) or any value under proof.
- **Independent validation.** Every hand list is compared to a brute force that does not use the hand structure (`letter_once.py` enumerates all 3^14 labellings with |O| = 4). Every formula in §4 is checked exhaustively on all subsets of Q3/Q4, or on all exterior vertices of all 15,360 Q5 snakes.

## 7. Verification inventory (`research/verification/s032/`)

`run_all.sh` rebuilds every log deterministically (about 28 s on one core) and builds the S029 enumerator `lf_count.c` (unchanged) into `$TMPDIR`. `logs/SHA256SUMS` holds the checksums. Every computation is one of:
- in Q3–Q5;
- Q4 labellings;
- a placement count of 4 vertices in Q6;
- verification of explicit Q5 objects placed in Q7.

| script | statement | log |
|---|---|---|
| `letter_once.py` | Theorem 1.1, Lemmas 1.2–1.3, Table 1.4, Corollary 1.6 (S029 list cross-check) | `letter_once.log` |
| `c3_structure.py` | Proposition 2.1 (families, partner rule) | `c3_structure.log` |
| `q7_free0.py` | Proposition 3.1 (type splits incl. end crossings; 6 orbits) | `q7_free0.log` |
| `huang_load.py` | Lemma 4.1 (all subsets of Q3, Q4), Proposition 4.3 (all Q5 snakes), Theorem 4.5 (exact integer model), Proposition 4.7 (floating point), Proposition 4.8 (63,305 ladders), Proposition 4.9 (exact) | `huang_load.log` |
| `s032lib.py` | helpers (imports `../s031/s031lib.py`, `../s030/s030lib.py`) | — |

There is no snake or coil search in any cube, no SAT/ILP, and no stochastic or open-ended search.

## 8. Status labels

**Proved by hand:**
- Theorem 1.1, Lemmas 1.2–1.3, Corollary 1.6;
- Observation 2.2;
- Proposition 3.1 (counting part);
- Lemma 4.1, Corollaries 4.2, 4.4 and 4.6;
- Propositions 4.3 and 4.8;
- Theorem 4.5;
- Proposition 4.9 (exact arithmetic);
- §4.10 (a)–(d) (necessary conditions).

**Computer-assisted (Q5 level), validated by independent brute force:**
- Proposition 2.1;
- Theorem 2.3's c = 3 (24 labellings) and c = 4 cases;
- the orbit count in Proposition 3.1(5).

**Computational evidence only:**
- Proposition 4.7.

**Not achieved:**
- a fully human Q6 (c = 3 partner rule, c = 4);
- Q7 c = 1;
- any Q9 exclusion.

**Open:**
- the partner rule;
- c = 4 by hand;
- a Lemma-W analogue for the six Q7 c = 4 placements;
- a near-clean ladder lemma at Q9;
- the S009 per-profile filters on low-load populations.

### 5.1 Addendum after the session close (owner discussion, 19 December 2026)
Two 2026 papers on the asymptotic problem were read at abstract level after the session:
- T. Taylor, arXiv 2609.27483 (September 2026): s(n) >= (17/48)·2^n for n >= 21 (same for coils), improving Abbott–Katchalski's 77/256, with explicit records for n = 13–20.
- K. Byrnes, E. Harley, F. Spinu, arXiv 2610.36461 (October 2026), coils only: an LP over exterior-degree classes with square-counting identities and Zémor's heavy-segment inequalities gives S_n <= 2^(n−1)(1 − 1/(30√(3n)) + O(1/n)) for n >= 13. This is the same kind of local counting LP as S009 and as the moment layer of Proposition 4.9.

As far as these sources go, every known upper bound has leading constant 1/2. Formula attributions are from a partial reading and are to be verified in S033 Task 1.

## 9. Next

The owner redirected the programme at the S032 close (`AGENTS.md`, superseding instruction of the S032 close): the principal goal is now a **general theory valid for every dimension n**. The full prompt is in `NEXT.md` (S033, "Operation Every Dimension"). Its principal outcomes:
- the ε-theorem s(n) <= (1/2 − ε)·2^n for all large n, or an exact barrier for the local-counting and Huang-square routes;
- a connectivity–size trade-off for induced linear forests (Λ_n(k) against k);
- construction theorems against Taylor's 17/48;
- s(9) and the small cubes kept as calibration.
