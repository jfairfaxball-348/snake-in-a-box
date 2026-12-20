# S034 — Operation Long Cycles

Date: 19–20 December 2026. Branch `claude/modest-cray-ltsoex`. It started at `main` (`a0f9b14`), and the S033 close `607827d` (branch `claude/intelligent-feynman-1m1n9c`, with S031–S033) was merged into it before any work. Principal goal (owner, S032 close): general theory valid for every n. s(9) and the small cubes are calibration only.

Conventions: s(n) counts the **edges** of a longest induced path (snake) of Q_n, and c(n) is the length of a longest induced cycle (coil). Set sizes are **vertex** counts. N = 2^(n−1). For S ⊆ V(Q_n), T = V \ S is the exterior and D = N − |S| is the deficit. For a vertex x of either class:
- own(x) is the number of neighbours in x's class, and cross(x) = n − own(x). For x ∈ T these are r(x) and σ(x).
- e_k(x) = Σ over the cross neighbours u of (k − own(u)); e(x) = e_2(x).
- q(x) is the number of squares through x whose other three corners are in the other class.
- γ(x) is the number of y in x's class at Hamming distance 2 with exactly one common neighbour in x's class.
- A is Huang's signed adjacency matrix (A² = nI, every square negative). A_S and A_T are its principal blocks.

Nothing here alters the frozen S009 ≤ 240 proof, `formal/`, metadata, the Palomar package or `main`. No external contact was made and no data bank was downloaded. One arXiv paper (BHS 2610.36461) was read online for prior art.

## 0. Outcome

**Principal outcome.** S033's rigidity conjecture is now a theorem for every n ≥ 5, with a complete classification. The theorem is stable, with a polynomial constant. (U) is **not** proved. A constant-factor ("linear") stability statement would give (U); it is isolated as a conjecture. Exhaustive Q5 data show the constant 7 suffices there for 2-regular sets, and a construction shows 7 cannot be lowered in any dimension. The conjecture is reduced to a local spectral statement (Proposition 5.3).

1. **Degree duality (all n).** Let S be an exact half (|S| = 2^(n−1)) with Δ(S) ≤ k and ‖A_S‖² ≤ c < n. If n > (k+1)(c − k), then Δ(T) ≤ k, and T is k-regular when S is. For Δ(S) ≤ 2 this holds from n = 7, and it fails at n = 5.
2. **Classification of 2-regular exact halves (all n ≥ 5).** Up to automorphisms of Q_n there are exactly two: the square half and the eight-cycle half H_n. Their number is 2C(n,2) + 24C(n,4). The proof splits in two:
   - a purely combinatorial *partition theorem* (if both classes are 2-regular, the split is a square or octagon split; every n ≥ 3);
   - degree duality, which makes the complement 2-regular for n ≥ 7. For n = 5, 6 this step uses the exhaustive S033 enumeration.
3. **Quadratic stability (all n ≥ 7).** Let S have Δ(S) ≤ 2 and p path components. Let Λ' be the number of vertices on path components and on cycles other than 4-cycles and standard octagons. Then Λ' ≤ 11[(2n³ − 32n + 24)D/(n−6) + (2n² − 2n + 1)p]. So a set of size N − D with Δ ≤ 2 has all but O(n²(D + p)) of its vertices on 4-cycles and standard octagons. Hence:
   - coils: c(n) ≤ 2^(n−1)(1 − 1/(22n²) + O(n^(−3)));
   - snakes: s(n) + 1 ≤ 2^(n−1)(1 − 1/(22n²) + O(n^(−3))).

   For coils this is weaker than every published bound from Solov'eva (1987) on (§7). For snakes (induced paths), no deficit bound beyond Huang's was found in the sources read. Whether the published coil methods extend to paths was not checked (§7).
4. **The barrier is exact.** The pointwise spectral weight is fixed by local statistics: δ(x)/(n(n−4)) ≤ w(x) ≤ (δ(x)+4)/(n−2)² (Lemma 4.1), so w(x) = (r(x) − 2)/n + O(1/n). With the edge identity Σ_T(r−2) = 2(n−2)D − 2p, this shows that pointwise spectral counting loses exactly the factor n² between Theorem 4.6 and linear stability (§5.3).
   - Linear stability (Conjecture 5.1) would give c(n) ≤ (7/16)2^n and (U) for snakes.
   - The constant 7 cannot be lowered in any Q_n with n ≥ 5: Q5 contains 480 disjoint pairs of 14-coils, and their parity products have Λ'/D = 7.

| # | Result | Status |
|---|---|---|
| L1.1 | Local identity: γ(x) = (own(x) − k)(n − own(x)) + e_k(x) + 2q(x), every S, x, k | proved by hand; brute force on all subsets of Q4, pseudo-random subsets of Q5, Q6 |
| L1.2 | Exact half with ‖A_S‖² ≤ c < n ⇒ r² + γ_T ≤ c·r at every exterior vertex | proved; checked on all Q5 Δ ≤ 2 halves and all Q6 2-regular halves |
| T1.3 | Degree duality: n > (k+1)(c−k) ⇒ Δ(T) ≤ k; k-regular S ⇒ k-regular T | proved by hand; rule-defined k-regular halves k = 1..4, n ≤ 9 |
| C1.4 | n ≥ 7: Δ(S) ≤ 2 exact halves have Δ(T) ≤ 2 and come in complementary pairs; 2-regular ⇒ 2-regular; unions of k-subcubes ⇒ k-regular complement (n > k). Fails at n = 5 ([12c 2p 1p 1p] has Δ(T) = 3) | proved; n = 5 example from S033 data |
| L2.1–L2.8 | Square rule, lateral transport, word rules, corners, next-but-one rule, no "abca", exceptional pairs, 4-periodicity | proved by hand; checked on every half, n = 5..8 |
| T2.10 | Partition theorem: a split of V(Q_n) into two 2-regular classes is a square split or an octagon split (n ≥ 3) | proved by hand (purely combinatorial); exhaustive n = 3, 4, 5 |
| T2.11 | Classification: for n ≥ 5 every 2-regular exact half is a square or octagon half (2C(n,2) + 24C(n,4) sets; two orbits). Resolves S033 Cj2.6 (which is false as stated for n = 4) | proved by hand for n ≥ 7; n = 5, 6 computer-assisted (complete enumeration) |
| L4.1 | Weight inequalities (Δ(S) ≤ 2, n ≥ 5): spec(A_T²) = spec(A_S²) ⊎ {n}^(2D); with δ(x) := r² − 4r + γ_T(x) = (r−2)(n−2) − 4 + e(x) + 2q(x), δ(x)/(n(n−4)) ≤ w(x) ≤ (δ(x)+4)/(n−2)² and Σ_T w = 2D. Order-2, non-monotone variant of S033 T3.5(ii); the upper half is new | proved by hand; checked at every exterior vertex of all 26,237 2-regular sets of Q5, all Q5 snakes and Δ ≤ 2 halves, and the lifts |
| L4.2 | Edge identity Σ_T(r−2) = 2(n−2)D − 2p; for n ≥ 7: Σ_{r≥3}(r−2) ≤ 2n(n−4)D/(n−6), Σ_{r≤1}(2−r) ≤ 8(n−3)D/(n−6) + 2p, #{r = 2, e > 0} ≤ 2(n−1)p | proved by hand; checked on lifts in Q7, Q8 |
| L4.3 | Conditional local rules: Lemmas 2.5–2.8 hold at a position once explicit exterior vertices near it are good | proved by hand; checked on all data (hypothesis met 13,440 / 1,920 / 1,920 times in Q5) |
| T4.4 | Window lemma: a block of 6 consecutive vertices of a non-standard component has a bad exterior vertex in an explicit set U_t at distance ≤ 3 | proved by hand; checked (Q5 complete, lifts) |
| L4.5 | Meeting lemma: if b ∈ U_t, the block meets M_b = N_S(b) ∪ P_b, with \|M_b\| ≤ (n − r(b)) + C(r(b), 2); so b serves at most that many disjoint blocks | proved by hand; checked on 8.56 million (block, b) pairs |
| T4.6 | Quadratic stability (statement 3 above) | proved by hand; checked on all data |
| C4.7 | Coil deficit ≥ (n−6)N/(22n³ − 351n + 258); snake deficit ≥ (n−6)(N − 22n² + 22n − 11)/(22n³ − 351n + 258) (n ≥ 7) | proved; exact arithmetic for 7 ≤ n < 200 |
| Cj5.1 | Linear stability: Λ' ≤ C·D + poly(n)·p for an absolute C. C ≥ 7 in every Q_n, n ≥ 5. Among 2-regular sets of Q5, max Λ/D = 7, attained exactly at the 4,800 14-coils | conjecture; would give (U) for coils and snakes |
| Cj5.2 | Local weight: V(B) = Σ_{b∈U(B)} w(b)/((n − r(b)) + C(r(b),2)) ≥ c for every non-standard block B | conjecture; evidence: min V(B) ≥ 0.61 on every lift, decreasing from n = 7 to n = 8; the pointwise floor is of order 1/n² |
| P5.3 | Cj5.2 with constant c ⟹ Cj5.1 with C = 22/c and π(n) = 11 | proved by hand |
| §5.2 | Q5 contains 480 unordered disjoint pairs of 14-coils. So 2-regular sets with all cycles of length 14, density 7/16 and Λ'/D = 7 exist in every Q_n (n ≥ 5), and p°(14) = 7/8 at m = 5 | computer-assisted (complete Q5 list) + parity product |

## 1. The local identity and degree duality

**Lemma 1.1 (local identity).** For every S ⊆ V(Q_n), every vertex x and every integer k,
  γ(x) = (own(x) − k)(n − own(x)) + e_k(x) + 2q(x).

*Proof.* Let X be x's class, Y the other class, o = own(x) and c = n − o. For each pair of directions {i, j}, let Q_ij be the square on x, a = x⊕e_i, b = x⊕e_j and y = x⊕e_i⊕e_j. Count the pairs (u, y) with u a cross neighbour of x and y an own-class neighbour of u (y ≠ x is automatic). Their number is Σ_u own(u). Each such pair lies in a unique square Q_ij with y ∈ Y and u ∈ {a, b} ∩ Y.
- The q(x) squares with a, b, y ∈ Y contribute 2 each.
- A square is *mixed* if exactly one of a, b is in Y. Each mixed square with y ∈ Y contributes 1. There are oc mixed squares, and those with y ∈ X are exactly the pairs counted by γ(x). So the mixed squares with y ∈ Y number oc − γ(x).

Hence Σ_u own(u) = 2q + oc − γ, and e_k = kc − Σ_u own(u) = kc − 2q − oc + γ. ∎

This identity is local and holds for every S. For x ∈ T and k = 2 it is S033's identity (L) rewritten. The two forms are equivalent because γ_T(x) = ΣK(x) − r(x) − 2t(x).

**Lemma 1.2 (pointwise spectral bound).** Let |S| = N and ‖A_S‖² ≤ c < n. Then every x ∈ T satisfies r(x)² + γ_T(x) ≤ c·r(x).
*Proof.* By S033 Corollary 3.2, A_T = −B^(−1)A_S B. A_T is symmetric and similar to −A_S, so its spectrum lies in [−√c, √c], and A_T⁴ ⪯ cA_T². Now (A_T²)_xx = r(x), and (A_T⁴)_xx = ‖A_T²e_x‖² = r² + Σ_{y≠x} ((A_T²)_xy)². For y ≠ x, (A_T²)_xy is a signed sum over common T-neighbours. Two such terms cancel, because squares are negative, and in Q_n a pair at distance 2 has exactly two common neighbours. So (A_T²)_xy = ±1 exactly when y is counted by γ_T(x), and 0 otherwise. ∎

**Theorem 1.3 (degree duality).** Let S ⊆ V(Q_n) with |S| = 2^(n−1), Δ(S) ≤ k and ‖A_S‖² ≤ c < n. If n > (k+1)(c − k), then Δ(T) ≤ k. If moreover S is k-regular, then T is k-regular.
*Proof.* Take x ∈ T with r = r(x). Since Δ(S) ≤ k, e_k(x) ≥ 0, and q(x) ≥ 0. Lemmas 1.1 and 1.2 give
  (r − k)(n − r) ≤ (r − k)(n − r) + e_k(x) + 2q(x) = γ_T(x) ≤ r(c − r),
i.e. g(r) := r(n + k − c) − kn ≤ 0. Since c < n, g is increasing, and g(k+1) = (k+1)(n + k − c) − kn = n − (k+1)(c − k) > 0. So r ≤ k.
If S is k-regular, Σ_T r = n|T| − Σ_T σ = nN − (n − k)N = kN, and r ≤ k at each of the N exterior vertices forces r ≡ k. ∎

**Corollary 1.4.**
(a) n ≥ 7: an exact half with Δ(S) ≤ 2 has Δ(T) ≤ 2. Take k = 2 and c = 4, since ‖A_S‖ ≤ Δ(S). Then T is also an exact half with ‖A_T‖ = ‖A_S‖ ≤ 2, so such halves come in complementary pairs, and e(T) = e(S).
(b) n ≥ 7: if S is a 2-regular exact half, then T is 2-regular.
(c) If S is an exact half that is a disjoint union of induced k-subcubes (more generally, if A_S² = kI), then T is k-regular for every n > k. Here c = k, so the condition reads n > 0.
(d) For Δ(S) ≤ 3 with only the trivial bound c ≤ 9, the condition is n > 24. With c = ‖A_S‖² it is n > 4(c − 3); for example C×Q1 (c = 5) needs n ≥ 9.
(e) **Sharpness.** For n = 5 the conclusion of (a) fails: Q5 has 240 exact halves of type [12c 2p 1p 1p] through vertex 0 with Δ(T) = 3 (S033 data, re-run here). The cases n = 5, 6 are below the threshold, and n = 6 is open for Δ ≤ 2.
*Proof of (c).* Every square of Q_n is negative, so the Huang signing restricted to a subcube face is a signing with A² = kI. ∎

In the 2-regular case at n = 5, 6, Lemma 1.2 still forbids r ≥ 4. It allows r = 3 only with q(x) = 0 (and c = 4 when n = 6), and it gives no contradiction. There, complement regularity comes from the complete enumeration (§2.4).

## 2. Classification of 2-regular exact halves

Throughout §2.1–2.3, V(Q_n) = S ⊔ T, and **both classes induce 2-regular graphs**. This is all that is used. Every component is an induced cycle: *short* if it is a 4-cycle, *long* otherwise (length ≥ 6). For a vertex z:
- D(z) is the set of its two own directions;
- K(z) = [n] \ D(z) is the set of its n − 2 cross directions;
- for k, l ∈ K(z), z_kl = z ⊕ e_k ⊕ e_l. The corners z ⊕ e_k and z ⊕ e_l are of the other class, so q(z) = #{{k,l} ⊆ K(z) : z_kl in the other class}.

For a long component Z = (z_0, …, z_(L−1)) write z_t = z_(t−1) ⊕ e_(d_t), with indices mod L; d_t is the direction from z_(t−1) to z_t.

### 2.1 Local rules

**Lemma 2.1 (square rule).** q(z) = 0 if z lies on a 4-cycle, and q(z) = 1 if z lies on a long cycle. In the long case, E(z) denotes the unique *exceptional pair* {k, l} ⊆ K(z) with z_kl in the other class. All other pairs in K(z) have z_kl in z's class. For short z set E(z) = ∅.
*Proof.* Lemma 1.1 with k = 2: own(z) = 2, and e_2(z) = Σ over cross neighbours u of (2 − own(u)) = 0, because the other class is 2-regular. So γ(z) = 2q(z).
Let a, b be the own neighbours of z, and a', b' their other own neighbours. Any vertex counted by γ(z) is a' or b'.
- On a 4-cycle, a' = b' has two common own neighbours with z, so γ = 0.
- On a long cycle, a' ≠ b'. Each has exactly one common own neighbour with z: a second one for a' would be the own neighbour z ⊕ a ⊕ a' of z, i.e. b, and then a' = b'. So γ = 2. ∎

**Lemma 2.2 (lateral transport).** If k ∈ K(z) \ E(z), then D(z ⊕ e_k) = D(z).
*Proof.* z' = z ⊕ e_k is of the other class. Its neighbours z and z'⊕e_l = z_kl, for l ∈ K(z) \ {k}, are all of z's class by Lemma 2.1, since {k, l} ≠ E(z). That is n − 2 cross neighbours of z', which is all of them. So the two own directions of z' are the remaining ones, namely D(z). ∎

**Lemma 2.3 (word rules).** For a long component: d_t ≠ d_(t+1), d_t ≠ d_(t+2), and D(z_t) = {d_t, d_(t+1)}.
*Proof.* If d_t = d_(t+1), then z_(t+1) = z_(t−1). If d_t = d_(t+2), then z_(t+2) = z_(t−1) ⊕ e_(d_(t+1)) is an own neighbour of z_(t−1). So it is z_(t−2), which forces L = 4, or z_t, which is impossible at distance 2. ∎

**Lemma 2.4 (corners).** y_t := z_t ⊕ e_(d_t) ⊕ e_(d_(t+1)) = z_(t−1) ⊕ e_(d_(t+1)) = z_(t+1) ⊕ e_(d_t) is of the other class, lies on a long component, and has E(y_t) = D(z_t). The map t ↦ y_t is injective.
*Proof.* If y_t were of Z's class, it would be an own neighbour of z_(t−1) other than z_t, hence z_(t−2), giving d_(t−1) = d_(t+1) against Lemma 2.3.
- d_t and d_(t+1) are cross directions of y_t, since y_t ⊕ e_(d_t) = z_(t+1) and y_t ⊕ e_(d_(t+1)) = z_(t−1).
- y_t ⊕ e_(d_t) ⊕ e_(d_(t+1)) = z_t is of the other class, so {d_t, d_(t+1)} is an exceptional pair at y_t.
- Hence q(y_t) ≥ 1, so y_t is long and E(y_t) = {d_t, d_(t+1)} (Lemma 2.1).
- z_t = y_t ⊕ Σ_{i∈E(y_t)} e_i, so y_t determines t. ∎

**Lemma 2.5 (next-but-one rule).**
(a) d_(t−1), d_(t+2) ∈ D(y_t).
(b) For every long component, d_(t−1), d_(t+2) ∈ E(z_t).
*Proof.*
(a) Suppose d_(t+2) ∈ K(y_t). Since y_t ⊕ e_(d_t) = z_(t+1), the square through y_t, z_(t+1), z_(t+2) and y_t ⊕ e_(d_(t+2)) has all three of these corners in Z's class. So {d_t, d_(t+2)} is a second exceptional pair at y_t (d_(t+2) ∉ {d_t, d_(t+1)} by Lemma 2.3), which contradicts Lemma 2.1. The case d_(t−1) is symmetric, using z_(t−1) and z_(t−2).
(b) d_(t−1) ∈ K(z_t) by Lemma 2.3. If d_(t−1) ∉ E(z_t), Lemma 2.2 gives D(z_t ⊕ e_(d_(t−1))) = {d_t, d_(t+1)}. Then z_t ⊕ e_(d_(t−1)) ⊕ e_(d_t) is of the class opposite to Z. But it equals z_(t−2) ∈ Z. The case d_(t+2) is symmetric, using z_(t+2). ∎

**Lemma 2.6 (no "abca").** d_(t−1) ≠ d_(t+2).
*Proof.* Suppose d_(t−1) = d_(t+2) = a, and put b = d_t, c = d_(t+1). By Lemma 2.5(a), u = y_t ⊕ e_a is an own neighbour of y_t. Computing:
- u = z_(t−2) ⊕ e_c, so u ⊕ e_c = z_(t−2);
- u ⊕ e_b = z_(t−2) ⊕ e_b ⊕ e_c = z_(t+2).

So b and c are cross directions of u. Let Y be y_t's (long) component, and walk it as y_t → u → u'. Lemma 2.5(b) applied to Y at y_t (the role of d_(t+2) is played by the direction from u to u') puts that direction in E(y_t) = {b, c} (Lemma 2.4). But it is an own direction of u, a contradiction. ∎

**Lemma 2.7 (exceptional pairs).** E(z_t) = D(y_t) = {d_(t−1), d_(t+2)}.
*Proof.* Combine Lemma 2.5 (each side contains both elements) with Lemma 2.6 (the elements are distinct). ∎

**Lemma 2.8 (4-periodicity).** d_(t+4) = d_t for every t.
*Proof.* Let α = y_t ⊕ e_(d_(t+2)), an own neighbour of y_t by Lemma 2.7. Then α = z_(t+2) ⊕ e_(d_t).
- Walk y_t's component as y_t → α → α'. Lemma 2.5(b) at y_t puts the direction from α to α' in E(y_t) = {d_t, d_(t+1)}. It is not d_t, because α ⊕ e_(d_t) = z_(t+2) is of the other class. So D(α) = {d_(t+2), d_(t+1)}.
- d_t is a cross direction of z_(t+2): d_t ∉ D(z_(t+2)) = {d_(t+2), d_(t+3)} by Lemma 2.3 and by Lemma 2.6 at t+1.
- If d_t ∉ E(z_(t+2)) = {d_(t+1), d_(t+4)} (Lemma 2.7), then Lemma 2.2 gives D(α) = D(z_(t+2)) = {d_(t+2), d_(t+3)}. So d_(t+1) = d_(t+3), against Lemma 2.3.
- Hence d_t ∈ {d_(t+1), d_(t+4)}, and d_t = d_(t+4). ∎

### 2.2 Standard octagons and the partition theorem

Call a cycle a **standard octagon** if its direction word is abcdabcd with a, b, c, d distinct. It then lies in the 4-face spanned by e_a, e_b, e_c and e_d.

**Proposition 2.9.** Every long component Z is a standard octagon. Its corners {y_t} form a standard octagon Z' of the other class, and the 4-face F spanned by Z is Z ⊔ Z'. Every direction outside {a, b, c, d} is a cross direction at every vertex of F.
*Proof.*
- By Lemma 2.8 the word is 4-periodic. Any four consecutive directions are distinct: at distance 1 and 2 by Lemma 2.3, at distance 3 by Lemma 2.6. So z_(t+8) = z_t, while the partial sums of 1–7 consecutive directions are nonzero, so L = 8.
- The eight corners y_t are distinct (Lemma 2.4), lie in F, are of the other class, and are long.
- Their own directions D(y_t) = {d_(t−1), d_(t+2)} lie in {a, b, c, d} (Lemma 2.7). So the corners form a union of long own-cycles inside F with 8 vertices in total, which is a single octagon Z', standard by the first part. Hence F = Z ⊔ Z'.
- Every vertex of F has both own directions in {a, b, c, d}. ∎

**Theorem 2.10 (partition theorem).** Let n ≥ 3, and let V(Q_n) = S ⊔ T with both classes nonempty and inducing 2-regular subgraphs. Then exactly one of the following holds.
- *Square split:* for some pair {a, b} of directions and ρ ∈ {0, 1}, S = {v : Σ_{i∉{a,b}} v_i ≡ ρ mod 2}.
- *Octagon split (n ≥ 4):* for some 4-set {a, b, c, d}, writing v = (w, u) with w the {a, b, c, d}-coordinates, S = {(w, u) : w ∈ Z if |u| is even, w ∈ Z' if |u| is odd}, where (Z, Z') is one of the 24 ordered splits of Q4 into two induced 8-cycles.

There are exactly 2C(n,2) + 24C(n,4) such S. All octagon splits are equivalent to H_n under Aut(Q_n), and all square splits are equivalent to each other.

*Proof.*
- **Some component is long.** Let F be the 4-face of Proposition 2.9. Every direction k outside {a, b, c, d} is a cross direction at every vertex of F, so the classes on F ⊕ e_k are those on F, exchanged: (Z ⊕ e_k) ⊔ (Z' ⊕ e_k). Each of Z ⊕ e_k and Z' ⊕ e_k is an induced 8-cycle in one class whose vertices already have two own neighbours inside it, so it is a component. Proposition 2.9 applies again in F ⊕ e_k. The quotient of Q_n by F is connected (it is Q_(n−4)), so by induction every coset F ⊕ u carries Z ⊕ u or Z' ⊕ u according to the parity of u: the octagon split. Then no 4-cycle occurs.
- **All components are 4-cycles.** Take one, in the face spanned by e_a and e_b. All other directions are cross directions at its vertices (Lemma 2.2 with E = ∅), so its lateral copies are 4-cycles of the other class. The same induction gives the square split.
- **Counting.** Square splits: C(n,2) direction pairs and 2 parities. Octagon splits: C(n,4) four-sets times 24 ordered splits. Sets from different direction sets are distinct, since their own directions differ.
- **Orbits.** The 24 ordered splits of Q4 form a single orbit under Aut(Q4) (`rigidity.py` (f)). Translations exchange the parities. ∎

The proof never uses the size of S. For two 2-regular classes, |S| = |T| is automatic, since (n−2)|S| counts the S–T edges, as does (n−2)|T|.

### 2.3 The classification

**Theorem 2.11 (2-regular exact halves).** Let n ≥ 5 and let S ⊆ V(Q_n) be an induced 2-regular subgraph with |S| = 2^(n−1). Then S is a square half or an octagon half, as in Theorem 2.10. There are 2C(n,2) + 24C(n,4) of them, in two Aut(Q_n)-orbits: the square half and the eight-cycle half H_n (S033 Theorem 2).
*Proof.*
- For n ≥ 7, T is 2-regular by Corollary 1.4(b), and Theorem 2.10 applies.
- For n = 5, 6, T is 2-regular by the complete enumeration of 2-regular exact halves through vertex 0 (S033 `exact_half.c`; 70 and 195 sets, all with Δ(T) = 2, re-run here). Theorem 2.10 again applies. The enumerated family equals the rule-defined one (140 and 390 sets, `rigidity.py` (c)).

Status: by hand for n ≥ 7; computer-assisted for n = 5, 6 (the complement-regularity step only). ∎

**Corollary 2.12.**
(a) S033 Conjecture 2.6 holds for every n ≥ 5. As stated for n ≥ 4 it is false: Q4 has 180 induced 2-regular 8-vertex sets, of which only 36 have a 2-regular complement.
(b) For n ≥ 5, every induced 2-regular subgraph of Q_n other than the square and octagon halves has |S| ≤ 2^(n−1) − 2. Components are even cycles, so |S| is even and D ≥ 2. In particular c(n) ≤ 2^(n−1) − 2 for n ≥ 5, which is attained at n = 5 (c(5) = 14). This is weak, but it is exact at the first case.
(c) H_n is, up to automorphism, the unique exact-half 2-regular subgraph without 4-cycles. Exact halves admit no 6-cycles, no unbalanced or non-standard octagons, no cycles of length ≥ 10, and no mixture of 4-cycles and octagons.

### 2.4 Verification

`rigidity.py` checks:
- (a) the 24 ordered Q4 splits, each with word abcdabcd;
- (b) the rule-defined families for n = 5..8: 140, 390, 882 and 1,736 distinct sets, each 2-regular with 2-regular complement;
- (c) enumerated family = rule-defined family for n = 5, 6;
- (d) every lemma 2.1–2.8 on every half of these families;
- (e) the partition theorem by brute force over all subsets of Q3 (6 partitions) and Q4 (36), and over the complete list of 2-regular sets of Q5 (140);
- (f) one Aut(Q4)-orbit.

`duality.py` checks:
- Lemma 1.2 and the derived inequality at every exterior vertex of all 1,476 Δ ≤ 2 halves of Q5 and all 195 2-regular halves of Q6 (minimum slack 0);
- the spectrum relation;
- the rule-defined k-regular halves (k = 1..4, n ≤ 9).

`identities.py` checks Lemma 1.1 on 3,145,728 (subset, vertex, k) instances in Q4 and on fixed pseudo-random subsets of Q5 and Q6. 0 failures.

## 3. What the classification does and does not give

- S033 Corollary 2.3 showed that every component-blind inequality is tight at H_n. Theorem 2.11 adds that H_n and the square half are the **only** 2-regular sets of size exactly N (n ≥ 5). So connectivity is needed for (U), and exactness alone already forces a rigid structure.
- Exactness is not the issue for (U). A coil has deficit D ≥ 1, and Corollary 2.12(b) gives only D ≥ 2. What (U) needs is a quantitative version: if D is small, then most of S looks like H_n or the square half. That is the stability question of §4.
- The proof of §2 is local. Each lemma uses the classes of a bounded set of exterior vertices near a position of the component. So the natural stability statement is: wherever the hypotheses of the local lemmas hold, the component is a standard octagon or a 4-cycle; where they fail, there is an exterior vertex of the wrong degree ("bad"), and bad vertices cost deficit. §4 makes this precise.
- Degree duality (Theorem 1.3) is an exact-half statement. Its quantitative form for D > 0 is Lemma 4.1: the exterior then carries 2D units of spectral weight instead of 0.

## 4. Stability: quadratic in n

### 4.1 Setting

Throughout §4, S ⊆ V(Q_n) with Δ(S) ≤ 2 and n ≥ 5. Each component of S is an induced path (an isolated vertex counts as a path) or an induced cycle.
- p is the number of path components.
- A cycle of length ≥ 6 is *long*. "Standard octagon" is as in §2.2.
- Λ' is the number of vertices on path components plus the number on long cycles that are not standard octagons.
- By Huang, |S| ≤ N, so D ≥ 0.
- An exterior vertex x ∈ T is **good** if r(x) = 2 and e(x) = 0, that is, x has exactly two T-neighbours and every S-neighbour of x has S-degree 2. Otherwise x is **bad**. When S is 2-regular, e ≡ 0, so good just means r = 2.

The bad vertices split into three kinds: r ≥ 3; r ≤ 1; and r = 2 with e > 0.

### 4.2 Spectral weight

Write A = [[A_S, B], [Bᵀ, A_T]]. A² = nI gives A_S² + BBᵀ = nI and A_T² + BᵀB = nI.

**Lemma 4.1 (weight inequalities).** Let n ≥ 5 and Δ(S) ≤ 2.
(a) spec(A_T²) = spec(A_S²) ⊎ {n}^(2D). Let K be the n-eigenspace of A_T² (dimension 2D), P_K its orthogonal projection, and w(x) = ‖P_K e_x‖². Then Σ_T w = 2D and 0 ≤ w ≤ 1.
(b) For every x ∈ T, with δ(x) := r(x)² − 4r(x) + γ_T(x),
  δ(x)/(n(n−4)) ≤ w(x) ≤ (δ(x) + 4)/(n−2)².
(c) δ(x) = (r−2)(n−2) − 4 + e(x) + 2q(x). In particular w(x) = 0 when r = 2 and e = q = 0. For r ≥ 3, w(x) ≥ (r−2)(n−6)/(n(n−4)).

*Proof.*
(a) ‖A_S‖ ≤ Δ(S) ≤ 2, so BBᵀ = nI − A_S² ⪰ (n−4)I is invertible. The nonzero spectra of BᵀB and BBᵀ agree, so BᵀB has the |S| eigenvalues of nI − A_S² and 0 with multiplicity |T| − |S| = 2D. Hence A_T² = nI − BᵀB has spectrum spec(A_S²) ⊎ {n}^(2D). Moreover n > 4 ≥ ‖A_S²‖, so K is exactly the n-eigenspace, and tr P_K = 2D.
(b) A_T²(A_T² − 4I) = n(n−4)P_K + R, where R acts on K^⊥ with eigenvalues μ(μ − 4) for μ ∈ spec(A_S²) ⊆ [0, 4]. Hence −4P_(K^⊥) ⪯ R ⪯ 0. The diagonal entry at x of the left side is (A_T⁴)_xx − 4(A_T²)_xx = r² + γ_T(x) − 4r = δ(x) (proof of Lemma 1.2). So n(n−4)w(x) − 4(1 − w(x)) ≤ δ(x) ≤ n(n−4)w(x), which is (b).
(c) Lemma 1.1 at x ∈ T with k = 2 gives γ_T(x) = (r−2)(n−r) + e(x) + 2q(x), and r² − 4r + (r−2)(n−r) = (r−2)(n−2) − 4. For r ≥ 3, δ(x) ≥ (r−2)(n−2) − 4(r−2). ∎

Attribution and role.
- Part (a) is S033 Theorem 3 in squared form.
- Part (b) applies the mechanism of S033 Theorem 3.5(ii) (evaluate a test function of A_T² at e_x) to the **non-monotone** test function g(λ) = λ(λ − 4). This g vanishes at 0 and 4 and is ≤ 0 on spec(A_T²|_(K^⊥)) ⊆ [0, 4].
- The gain over the order-1 bound w ≥ (r − 4)_+/(n − 4) of S033 is that the lower bound is positive from r = 3. That is what lets "bad" mean r ≠ 2 in §4.4.
- The upper half of (b) was not in S033. It says the pointwise weight is fixed by the local statistics (r, e, q) of x up to w(x) ≤ (r−2)/(n−2) + (e + 2q)/(n−2)². This is used in §5.3.

**Lemma 4.2 (bad-vertex counts).**
(a) (every n) Σ_T (r − 2) = 2(n−2)D − 2p.
(b) (n ≥ 7) Σ_{r≥3} (r − 2) ≤ 2n(n−4)D/(n−6).
(c) (n ≥ 7) Σ_{r≤1} (2 − r) ≤ 8(n−3)D/(n−6) + 2p.
(d) #{x ∈ T : r(x) = 2, e(x) > 0} ≤ 2(n−1)p.

*Proof.*
(a) Count S–T edges twice: Σ_S (n − deg_S) = n|T| − Σ_T r. Here Σ_S deg_S = 2|E(S)| = 2(|S| − p), |S| = N − D and |T| = N + D. So Σ_T r = 2nD + 2(N − D) − 2p, and subtracting 2|T| gives (a).
(b) For r ≥ 3, Lemma 4.1(c) gives (r−2)(n−6) ≤ δ(x) ≤ n(n−4)w(x). Sum over r ≥ 3 and use Σ w ≤ 2D.
(c) Σ_{r≤1}(2−r) = Σ_{r≥3}(r−2) − Σ_T(r−2). Apply (a) and (b): 2n(n−4)D/(n−6) − 2(n−2)D = 8(n−3)D/(n−6).
(d) Such an x is adjacent to an S-vertex of degree ≤ 1. A path with ≥ 2 vertices has two ends, each with n − 1 exterior neighbours. An isolated vertex has n ≤ 2(n−1). ∎

Remark. In (b), the spectral input is only Σ_{r≥3} w ≤ 2D, i.e. w ≥ 0 elsewhere. What it really controls is (c): exterior vertices with at most one exterior neighbour. (a) is elementary. The bad mass Σ_{r≥3}(r−2) is about 2nD **by (a) alone**, whatever S looks like.

### 4.3 The local rules with explicit hypotheses

Let Z be a long cycle or a path component of S, with vertices z_t and directions d_t (z_t = z_(t−1) ⊕ e_(d_t)), indices mod L for a cycle. For a path p_0 … p_(s−1), a statement at position t is used only when every index it mentions lies in [0, s−1]. For every long cycle and every interior stretch of a path:
- the word rules of Lemma 2.3 hold (d_t ≠ d_(t+1), d_t ≠ d_(t+2), D(z_t) = {d_t, d_(t+1)});
- y_t := z_t ⊕ e_(d_t) ⊕ e_(d_(t+1)) lies in T.

The proofs in §2 used only that S is induced with Δ ≤ 2 for these two facts. For the second: y_t ∈ S would be an S-neighbour of z_(t−1) other than z_t, hence z_(t−2), forcing d_(t−1) = d_(t+1). (At a path end, z_(t−1) has no second S-neighbour.)

Put Y_t := {y_t} ∪ N_T(y_t) and R_t := N_T(z_t) ∪ N_T(z_(t+2)) ∪ Y_t ∪ Y_(t+1) ∪ Y_(t+2).

**Lemma 4.3 (conditional local rules).**
(a) If every vertex of N_T(z_t) is good, then q(z_t) = 1 and d_(t−1), d_(t+2) ∈ E(z_t). Here E(z_t) is the unique pair {k, l} ⊆ K(z_t) with z_t ⊕ e_k ⊕ e_l ∈ T.
(b) If every vertex of Y_t is good, then:
  - q(y_t) = 1 and E(y_t) = {d_t, d_(t+1)};
  - d_(t−1), d_(t+2) ∈ D(y_t), the T-directions of y_t;
  - (T-side next-but-one rule) if u is a T-neighbour of y_t, then the direction from u to its other T-neighbour lies in E(y_t);
  - d_(t−1) ≠ d_(t+2).
(c) If every vertex of Y_t ∪ Y_(t+1) ∪ Y_(t+2) ∪ N_T(z_(t+2)) is good (in particular, if R_t is good), then d_(t+4) = d_t.

*Proof.* Throughout, Lemma 1.1 is used with k = 2.

(a) **q(z_t) = 1.** At z_t ∈ S, own(z_t) = 2, so γ_S(z_t) = e_2(z_t) + 2q(z_t), where e_2(z_t) = Σ_{u∈N_T(z_t)}(2 − r(u)) = 0 by hypothesis. Now γ_S(z_t) = 2, as in Lemma 2.1:
- the S-vertices at distance 2 with exactly one common S-neighbour are among z_(t−2) and z_(t+2);
- these are distinct, because Z is long;
- each has only one common S-neighbour with z_t: the fourth corner z_t ⊕ e_(d_(t−1)) is not in S, since it would be z_(t+1) and force d_(t+1) = d_(t−1).

So q(z_t) = 1.

**d_(t−1) ∈ E(z_t).** d_(t−1) ∈ K(z_t) by the word rules. Suppose d_(t−1) ∉ E(z_t), and let z' = z_t ⊕ e_(d_(t−1)) ∈ N_T(z_t). Its neighbours z_t and z_t ⊕ e_(d_(t−1)) ⊕ e_l, for l ∈ K(z_t) \ {d_(t−1)}, are all in S. That is n − 2 S-neighbours. Since z' is good, r(z') = 2, so its T-directions are exactly D(z_t) = {d_t, d_(t+1)}. But z' ⊕ e_(d_t) = z_(t−2) ∈ S, a contradiction. The case d_(t+2) is symmetric, using z_(t+2).

(b) **q(y_t) = 1.** y_t is good, so γ_T(y_t) = 2q(y_t). The square through y_t, z_(t+1), z_t, z_(t−1) has its three other corners in S, so q(y_t) ≥ 1 and γ_T(y_t) ≥ 2.

Let a, b be the two T-neighbours of y_t. Both are good, so each has exactly one further T-neighbour, a' and b'. Every vertex counted by γ_T(y_t) is a' or b'. If a' = b', then γ_T(y_t) = 0. So γ_T(y_t) ≤ 2, which gives q(y_t) = 1 and a' ≠ b'. The square in directions d_t, d_(t+1) is then the only exceptional one, so E(y_t) = {d_t, d_(t+1)}.

**d_(t+2) ∈ D(y_t).** If not, y_t ⊕ e_(d_(t+2)) ∈ S. Then the square y_t, z_(t+1), z_(t+2), y_t ⊕ e_(d_(t+2)) has three corners in S, and d_(t+2) ∉ {d_t, d_(t+1)}. So {d_t, d_(t+2)} is a second exceptional pair, against q(y_t) = 1. The same holds for d_(t−1), using z_(t−1) and z_(t−2).

**T-side next-but-one rule.** Let u = y_t ⊕ e_a be a T-neighbour of y_t, and let g be the other T-direction of y_t. Let f be the direction from u to its other T-neighbour u' (u is good, so u' is unique). Then f ≠ a. Also f ≠ g, since otherwise y_t, u, u', y_t ⊕ e_g is a T-square, giving a' = b' above. So f ∈ K(y_t).

Suppose f ∉ E(y_t), and let y' = y_t ⊕ e_f ∈ S. Its neighbours y_t and y_t ⊕ e_f ⊕ e_l, for l ∈ K(y_t) \ {f}, are in T, because the corresponding pairs are not exceptional. Also y' ⊕ e_a = u ⊕ e_f = u' ∈ T. So y' has at most one S-neighbour (only direction g remains). But y' ∈ N_S(y_t) and e(y_t) = 0 force deg_S(y') = 2, a contradiction. Hence f ∈ E(y_t).

**No "abca".** Suppose d_(t−1) = d_(t+2) = a, and put b = d_t and c = d_(t+1). Then u = y_t ⊕ e_a ∈ T, and u = z_(t−2) ⊕ e_c. Computing:
- u ⊕ e_c = z_(t−2) ∈ S;
- u ⊕ e_b = z_(t−2) ⊕ e_b ⊕ e_c = z_(t+2) ∈ S.

So b and c are S-directions of u. By the rule just proved, the T-direction f of u lies in E(y_t) = {b, c}, a contradiction.

(c) Let α = y_t ⊕ e_(d_(t+2)) = z_(t+2) ⊕ e_(d_t). This is a T-neighbour of y_t by (b).
1. By the T-side rule at y_t (hypothesis Y_t), the direction from α to its other T-neighbour lies in {d_t, d_(t+1)}. It is not d_t, because α ⊕ e_(d_t) = z_(t+2) ∈ S. So D(α) = {d_(t+2), d_(t+1)}.
2. d_t ∈ K(z_(t+2)): we have d_t ≠ d_(t+2) by the word rules, and d_t ≠ d_(t+3) by (b) at t+1 (hypothesis Y_(t+1)).
3. If d_t ∉ E(z_(t+2)), the lateral-transport argument of (a) applies to α ∈ N_T(z_(t+2)). It uses q(z_(t+2)) = 1 (hypothesis N_T(z_(t+2))) and r(α) = 2, and gives D(α) = D(z_(t+2)) = {d_(t+2), d_(t+3)}. Then d_(t+1) = d_(t+3), against the word rules.
4. So d_t ∈ E(z_(t+2)). By (a) at t+2, E(z_(t+2)) ∋ d_(t+1), d_(t+4). By (b) at t+2 (hypothesis Y_(t+2)), d_(t+1) ≠ d_(t+4). Hence E(z_(t+2)) = {d_(t+1), d_(t+4)}, and since d_t ≠ d_(t+1), d_t = d_(t+4).

The set N_T(z_t) in R_t is not used. ∎

When both classes are 2-regular, every exterior vertex is good, and Lemma 4.3 recovers Lemmas 2.5–2.8.

### 4.4 The window lemma

A **block** is B_t = {z_t, …, z_(t+5)}: six consecutive vertices of a long cycle (any t), or of a path p_0 … p_(s−1) with 3 ≤ t ≤ s − 9. Put
  U_t := ⋃_{j=t}^{t+5} (N_T(z_j) ∪ Y_j).

**Theorem 4.4 (window lemma).** If Z is a path or a long cycle that is not a standard octagon, then every block of Z has a bad vertex in U_t.

*Proof.* Suppose U_t is good.
- R_t, R_(t+1), R_(t+2), R_(t+3) ⊆ U_t, so Lemma 4.3(c) gives d_(t+4+i) = d_(t+i) for i = 0, 1, 2, 3.
- a = d_t, b = d_(t+1), c = d_(t+2), d = d_(t+3) are distinct: at distance 1 and 2 by the word rules, and d_t ≠ d_(t+3) by Lemma 4.3(b) at t+1.
- So d_t … d_(t+7) = abcdabcd, and z_(t+7) = z_(t−1) ⊕ 2(e_a + e_b + e_c + e_d) = z_(t−1).
  - On a path (all indices lie in [1, s−1] since 3 ≤ t ≤ s−9), two distinct positions give the same vertex: impossible.
  - On a cycle of length L, z_(t+7) = z_(t−1) forces L | 8. So L = 8 and the word is abcdabcd: a standard octagon, against the hypothesis. ∎

### 4.5 Charging

For b ∈ T let
  P_b := {b ⊕ e_i ⊕ e_k ∈ S : i ≠ k, b ⊕ e_i ∈ T and b ⊕ e_k ∈ T}  and  M_b := N_S(b) ∪ P_b.
Then |M_b| ≤ (n − r(b)) + C(r(b), 2).

**Lemma 4.5 (meeting lemma).** If b ∈ U_t, then B_t ∩ M_b ≠ ∅. Hence, in any family of pairwise disjoint blocks, b lies in U_t for at most f(r(b)) := (n − r(b)) + C(r(b), 2) of them.

*Proof.* b ∈ N_T(z_j) ∪ {y_j} ∪ N_T(y_j) for some z_j ∈ B_t.
- **b ∈ N_T(z_j).** Then z_j ∈ N_S(b).
- **b = y_j.** Then z_(j−1) = y_j ⊕ e_(d_(j+1)) and z_(j+1) = y_j ⊕ e_(d_j) are in N_S(b). B_t is an interval of six positions containing j, so it contains j − 1 or j + 1.
- **b = y_j ⊕ e_k with b ∈ T.** Then k ∉ {d_j, d_(j+1)}, since those neighbours of y_j are z_(j±1) ∈ S.
  - B_t contains {z_(j−2), z_(j−1)} or {z_(j+1), z_(j+2)}: an interval of length 6 containing j either starts at or before j − 2, or contains j + 1 and j + 2. Say it contains z_(j−2) and z_(j−1); the other case is symmetric.
  - The common neighbours of b and z_(j−1) = b ⊕ e_k ⊕ e_(d_(j+1)) are y_j ∈ T and v = b ⊕ e_(d_(j+1)).
  - If v ∈ T, then z_(j−1) ∈ P_b.
  - If v ∈ S, then v is an S-neighbour of z_(j−1) other than z_j (v ≠ z_j because k ≠ d_j). So v = z_(j−2) ∈ N_S(b).
  - Either way B_t meets M_b.

Disjoint blocks meet M_b in disjoint sets, so at most |M_b| of them meet it. ∎

**Theorem 4.6 (quadratic stability).** For n ≥ 7 and every S ⊆ V(Q_n) with Δ(S) ≤ 2,
  Λ' ≤ 11 [ (2n³ − 32n + 24) D/(n − 6) + (2n² − 2n + 1) p ].

*Proof.*
1. **Choose disjoint blocks.** In each long cycle that is not a standard octagon, of length L, take the ⌊L/6⌋ ≥ 1 blocks starting at t = 0, 6, 12, …. Then L ≤ 6⌊L/6⌋ + 5 ≤ 11⌊L/6⌋. In each path with s vertices, take the blocks starting at t = 3, 9, … with t ≤ s − 9. Their number β satisfies s ≤ 6β + 11. So Λ' ≤ 11β_total + 11p.
2. **Charge.** Charge each chosen block to a bad vertex of its U_t (Theorem 4.4). By Lemma 4.5, a bad vertex b receives at most f(r(b)) charges.
3. **Bound f.** For 3 ≤ r ≤ n, f(r) ≤ n(r − 2): f is convex in r, and the inequality holds at r = 3 (n ≤ n) and at r = n (n(n−1)/2 ≤ n(n−2)). Also f(0) = n ≤ 2(n−1), f(1) = n − 1, and f(2) = n − 1.
4. **Sum.** By Lemma 4.2,
   β_total ≤ n Σ_{r≥3}(r−2) + (n−1) Σ_{r≤1}(2−r) + (n−1)·#{r = 2, e > 0}
   ≤ [2n²(n−4) + 8(n−1)(n−3)] D/(n−6) + 2(n−1)p + 2(n−1)²p
   = (2n³ − 32n + 24) D/(n−6) + 2n(n−1) p.
5. Combine with step 1. ∎

**Corollary 4.7.** Let n ≥ 7.
(a) Coils: c(n) ≤ N − ⌈(n−6)N/(22n³ − 351n + 258)⌉ = N(1 − 1/(22n²) + O(n^(−3))).
(b) Snakes: s(n) + 1 ≤ N − ⌈(n−6)(N − 22n² + 22n − 11)/(22n³ − 351n + 258)⌉ = N(1 − 1/(22n²) + O(n^(−3))).
  - This first gives a deficit D ≥ 1 at n = 13: s(13) ≤ 4094, against Huang's 4095.
  - At n = 20 it gives D ≥ 43.
(c) Structure: every S with Δ(S) ≤ 2 and |S| ≥ N − D has all but at most 11[(2n³ − 32n + 24)D/(n−6) + (2n² − 2n + 1)p] vertices on 4-cycles and standard octagons.

*Proof.*
(a) A longest coil has length c(n) ≥ 10, so it is not a 4-cycle or a standard octagon, and Λ' = c(n) = N − D with p = 0. Put A_n = 11(2n³ − 32n + 24)/(n−6). Theorem 4.6 gives N − D ≤ A_n D, so D ≥ N/(1 + A_n) = (n−6)N/(22n³ − 351n + 258).
(b) The same with p = 1 and Λ' = s(n) + 1 = N − D: N − D ≤ A_n D + 11(2n² − 2n + 1).
(c) Restates Theorem 4.6.

`calibration.py` re-derives the constants in exact arithmetic for 7 ≤ n < 200. ∎

The constant 88 recorded during the session (an earlier count f(r) ≤ n + r(n−3)) is superseded; see §9.

### 4.6 Verification of §4

`stability.py` checks the following on all 26,237 2-regular sets of Q5 and on the 18 rule-defined lifts to Q7 and Q8. The lifts are parity products A × even ∪ B × odd of a Q5 set A with a non-standard long component and a largest 2-regular B disjoint from A, one per size type.
- Both weight inequalities of Lemma 4.1 at every exterior vertex, and Σ w = 2D.
- Lemma 4.3 wherever its hypothesis holds:
  - Q5: (a) 13,440 times, (b) 1,920 times, (c) 1,920 times;
  - lifts: never met (see §8).
- Theorem 4.4 on every block (265,920 in Q5; 1,068 in the lifts).
- Lemma 4.5 on 4,782,432 (block, b) pairs. In 1,151,016 of them the block misses N_S(b), so P_b is genuinely needed. The largest charge observed is 5.
- Lemma 4.2 and Theorem 4.6 on the lifts.

`stability_paths.py` checks the same statements in the Δ ≤ 2 sense (good = r = 2 and e = 0) on:
- all 15,360 labelled 14-vertex snakes of Q5 and all 1,476 Δ ≤ 2 exact halves of Q5;
- lifts to Q7 and Q8 of every 16th snake with a largest disjoint 2-regular set (960 pairs).

It covers 51,360 blocks in Q5 and 80,424 in the lifts, and 3,776,312 (block, b) pairs, 711,296 of which need P_b. Everything passes. The largest Λ'/D observed is 7.

## 5. Linear stability: conjecture, reduction, constructions, barrier

### 5.1 The conjecture and what it gives

**Conjecture 5.1 (linear stability).** There is an absolute constant C, and a polynomial π(n), such that for every n ≥ 5 and every S ⊆ V(Q_n) with Δ(S) ≤ 2:
  Λ' ≤ C·D + π(n)·p.

Theorem 4.6 is this statement with C replaced by 22n²(1 + O(1/n)) and π(n) = 11(2n² − 2n + 1). Only the coefficient of D has to become absolute. If the conjecture holds:
- Coils: c(n) ≤ (C/(C+1))·2^(n−1).
- Snakes: s(n) + 1 ≤ (C/(C+1))·2^(n−1) + π(n). So lim sup s(n)/2^n ≤ C/(2(C+1)) < 1/2. This is (U).
- Long cycles: a 2-regular set whose cycles all have length ≥ 9 has p = 0 and Λ' = |S|. So the conjecture gives b°(L) ≤ C/(2(C+1)) for every L ≥ 9, where b° is the 2-regular version of S033's b(L).
  - For Δ ≤ 2 sets with long path components the term π(n)p does not become small, because p can be as large as |S|/L.
  - The Δ ≤ 2 version of b(L) would therefore need π(n) ≤ εL. That holds only for L ≫ n², not for fixed L.

**The constant cannot be below 7, in any dimension.** Q5 contains 4,800 labelled 14-coils. These are the only 2-regular sets of size 14 in Q5, and they form 480 unordered disjoint pairs (`barrier_data.py` (a)). Let (A, B) be a disjoint pair, and for n ≥ 6 let S = A × E ∪ B × O ⊆ Q5 × Q_(n−5), where E and O are the even and odd vectors (S030 Lemma 2.9). Then:
- S is induced and 2-regular, and every component is a copy of A or B, so every cycle has length 14;
- |S| = 14·2^(n−5) = (7/16)·2^n and D = 2^(n−4) = N/8;
- Λ' = |S| = 7D.

For n = 5 the 14-coil itself has Λ'/D = 14/2 = 7. So C ≥ 7, and the conjecture with C = 7 would be sharp at every n. Among all 26,237 2-regular sets of Q5, the largest Λ/D is exactly 7, attained only by the 14-coils. Among the 15,360 snakes and 1,476 Δ ≤ 2 halves of Q5, the largest Λ'/(D + p) is 16/3 (type [12c 2p 1p 1p]). Δ ≤ 2 sets of Q5 of other sizes were not enumerated.

**Calibration of C = 7.**
- It would give c(n) ≤ 7·2^(n−4). That is attained at n = 5 (c(5) = 14) and holds at n = 6, 7, 8 (26 ≤ 28, 48 ≤ 56, 96 ≤ 112).
- It would give s(n) + 1 ≤ (7/8)N + π(n). With the Q5-type constant π = 7 it would give s(9) ≤ 223, against the proved 240.
- The best constructions (Taylor 17/48 ≈ 0.354; Snevily's conjectured 3/8 for coils) lie below 7/16 = 0.4375.

So C = 7 is consistent with every value known to this repository. It is evidence, not a claim.

### 5.2 A reduction to a local spectral statement

For a block B with window U(B), and f(r) = (n − r) + C(r, 2) as in Lemma 4.5, put
  V(B) := Σ_{b ∈ U(B)} w(b)/f(r(b)).

**Conjecture 5.2 (local weight).** There is an absolute c > 0 such that, for every n ≥ 7 and every S with Δ(S) ≤ 2, every block B of a path component or of a long cycle that is not a standard octagon has V(B) ≥ c.

**Proposition 5.3.** If Conjecture 5.2 holds with constant c, then Conjecture 5.1 holds with C = 22/c and π(n) = 11.
*Proof.* Choose disjoint blocks as in the proof of Theorem 4.6. Let mult(b) be the number of chosen blocks with b ∈ U(B). Lemma 4.5 gives mult(b) ≤ f(r(b)). Then
  c·#blocks ≤ Σ_B V(B) = Σ_b w(b)·mult(b)/f(r(b)) ≤ Σ_b w(b) = 2D.
Hence Λ' ≤ 11·#blocks + 11p ≤ (22/c)D + 11p. ∎

Proposition 5.3 needs only n ≥ 5 (Lemma 4.1). What Lemma 4.1 alone guarantees is V(B) ≥ min over bad b of w(b)/f(r(b)), which is of order 1/n². Conjecture 5.2 asks for a constant: this is precisely the gap.

**Evidence** (`barrier_data.py` (b), the 18 rule-defined lifts to Q7 and Q8, every block):

| pair type (\|A\|, \|B\|) | n = 7: min V(B) | n = 8: min V(B) | n = 7: min W(B) | n = 8: min W(B) |
|---|---|---|---|---|
| (12, 12) | 1.145 | 1.084 | 13.29 | 16.04 |
| (10, 14) | 1.215 | 1.110 | 11.55 | 14.06 |
| (6, 14) | 1.196 | 1.042 | 13.43 | 13.82 |
| (14, 8) | 1.222 | 1.176 | 12.36 | 15.46 |
| (14, 10) | 0.983 | 0.901 | 8.97 | 10.64 |
| (8, 12) | 1.151 | 1.018 | 13.75 | 15.05 |
| (10, 12) | 1.230 | 1.150 | 13.68 | 16.10 |
| (14, 14) | 0.676 | 0.619 | 6.47 | 7.65 |
| (8, 14) | 1.001 | 0.828 | 11.20 | 11.31 |

Here W(B) = Σ_{b∈U(B)} w(b); Lemma 4.1 guarantees only 0.048 (n = 7) and 0.063 (n = 8). min V(B) ≥ 0.61 throughout, but it **decreases** from n = 7 to n = 8 for every pair type. Two dimensions of parity-product lifts cannot decide whether it stays bounded away from 0. This is weak evidence only.

### 5.3 The barrier, stated exactly

Theorem 4.6 loses n² against Conjecture 5.1 in two places, each of order n.
1. **Bad mass per unit deficit is about 2n, unavoidably.** Lemma 4.2(a) is an identity: Σ_T(r − 2) = 2(n−2)D − 2p. So any argument that charges blocks to units of exterior excess r − 2 has about 2nD units to work with, not O(D). In the lifts Σ_{r≥3}(r−2) is 10D at n = 7 and 12D at n = 8 (`stability.log`).
2. **The pointwise spectral weight carries no more than the exterior degree.**
   - In the proof of the meeting lemma, every exterior square at x is the corner square of a degree-2 vertex z of S with y(z) = x, and the pairs of S-neighbours of x involved are distinct. So q(x) ≤ σ(x).
   - Also e(x) ≤ 2σ(x).
   - Lemma 4.1(b) then gives w(x) ≤ (r(x) − 2)/(n − 2) + 4(n − r(x))/(n − 2)² for every x ∈ T.

   So the diagonal of P_K equals (r − 2)/n up to O(1/n) at every vertex. The pointwise method cannot see more weight near a block than about (bad mass)/n, while one bad vertex with r = 3 may a priori serve up to f(3) = n disjoint blocks (Lemma 4.5). Whether that many is attainable was not decided.

What is missing is therefore **non-local** spectral information: a lower bound on tr(P_K P_X) for windows X = U(B) that beats Σ_{x∈X} δ(x)/(n(n−4)). Equivalently, one needs √n-eigenvectors of A_T that concentrate near non-standard blocks. The S033 picture (D = multiplicity of √n) is unchanged. What is new is the exact form of the local statement (Conjecture 5.2) that would turn it into a constant.

A natural source of such eigenvectors: for any g on V(Q_n), (√n I + A)g is a √n-eigenvector of A. If it is supported in T, it lies in K. For example, h_v = (√n I + A)e_v lies in K whenever v and all its neighbours are in T. Building localized K-vectors near a non-standard block from such pieces, and bounding their overlaps, is the concrete task left for S035.

### 5.4 Barrier constructions (Task 2, barrier route; Task 5)

- §5.1 gives, for every n ≥ 5, 2-regular sets with all cycles of length 14 and density 7/16.
  - In S033 notation this upgrades p(14) ≥ 7/8 from paths to cycles. The Q5 pair density for 2-regular sets with all cycles ≥ 14 is exactly 28/32 = 7/8, because the only 2-regular sets of Q5 with more than 14 vertices are the exact halves (Corollary 2.12(b)), whose cycles have length 4 or 8.
  - It gives b°(14) ≥ 7/16.
- **p(L) = 1 for every L is not decided.** Theorem 4.6 shows that in each Q_n a 2-regular set with all cycles of length ≥ 10 has density ≤ 1/2 − 1/(44n²)(1 + o(1)). That tends to 1/2, so it does not decide b°(L).
- p(9) was not decided. No new rule-defined pairs beyond the Q5 coil pairs were constructed (§8).
- The merge-loss programme (Task 5) was not attempted (§8).

## 6. Calibration

**Classification count** 2C(n,2) + 24C(n,4) (Theorem 2.10):

| n | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|
| halves | 140 | 390 | 882 | 1,736 | 3,096 | 5,130 | 8,030 | 12,012 |

The n = 5, 6 counts equal the complete enumerations (S033 `exact_half.c`; 70 and 195 sets through vertex 0, with complements 140 and 390). The n = 7, 8 counts were checked by building the families.

**Corollary 4.7 against published coil bounds** (`calibration.py`, exact arithmetic). Deficits are in vertices; "Solov'eva" is N(1 − 2/(n² − n + 2)) and "BHS" the n ≥ 13 rational bound, both as transcribed in PRIOR_ART_ASYMPTOTICS.md.

| n | N | coil D ≥ (C4.7) | Solov'eva deficit | BHS deficit | snake D ≥ (C4.7) |
|---|---|---|---|---|---|
| 7 | 64 | 1 | 3 | – | 0 |
| 9 | 256 | 1 | 7 | – | 0 |
| 13 | 4,096 | 1 | 52 | 114 | 1 |
| 15 | 16,384 | 3 | 155 | 401 | 2 |
| 20 | 524,288 | 44 | 2,745 | 10,005 | 43 |
| 25 | 16,777,216 | 951 | 55,739 | 265,374 | 951 |
| 30 | 536,870,912 | 22,074 | 1,231,356 | 7,165,263 | 22,073 |
| 40 | 5.50·10¹¹ | 13,406,582 | 7.04·10⁸ | 5.59·10⁹ | 13,406,581 |
| 60 | 5.76·10¹⁷ | 6.58·10¹² | 3.26·10¹⁴ | 3.99·10¹⁵ | 6.58·10¹² |

The ratio D·22n²/N tends to 1: 0.73 at n = 20, 0.94 at n = 100. For coils, Corollary 4.7 is about 44 times weaker than Solov'eva's 1987 bound (2/n² against 1/(22n²)), and much weaker than Snevily, Zémor and BHS.

**At s(9).** Corollary 4.7(b) gives nothing at n = 9 (D ≥ 0). The frozen S009 bound s(9) ≤ 240 is far stronger. The rigidity corollary 2.12(b) gives c(9) ≤ 254, which is far weaker than the published coil bounds; it is recorded as calibration only.

**Data versus the theorems** (exhaustive Q5, lifts in Q7, Q8):

| quantity | proved bound | largest observed |
|---|---|---|
| Λ'/D (2-regular, Q5) | 22n² regime | 7 (14-coils) |
| Λ'/D (lifts) | 11(2n³ − 32n + 24)/(n−6): 5,346 (n = 7), 4,356 (n = 8) | 7 |
| Σ_{r≥3}(r−2)/D (lifts) | 2n(n−4)/(n−6): 42 (n = 7), 32 (n = 8) | 10 (n = 7), 12 (n = 8) |
| largest charge of one bad vertex | f(r) | 7 (bound 22 at n = 8, r = 7) |

## 7. Prior art (Task 4) and novelty

**Byrnes–Harley–Spinu, arXiv 2610.36461 (HTML v1, read in full online this session).** The coil LP, with variables y_m = number of exterior vertices with exactly m coil neighbours (m = σ in this repository), coil length z and N = 2^(n−1):
- C1: Σ_m y_m = 2N − z.
- C2: Σ_m m·y_m = (n − 2)z.
- C3 (their Lemma 1, n ≥ 13): (n − 1)y_(n−1) + 4y_(n−2) − y_(n−3) ≤ 2z.
- C4: qz − Σ_m C(m, 2)y_m ≤ C(n, 2)N, with q = n² − 3n + 3.
- C5 (Zémor's lemma): Σ_{m≤M} m·y_m ≥ z/8, with M = ⌊3n/4⌋.
- C6a: Σ_m p_m y_m + 3a² Σ_{m≤M} y_m ≥ β_a(z − 10), with:
  - β_a = (a − 8)/3;
  - p_m = 7m − 8m²/n for m ≤ M;
  - p_m = 4m(n − m)/n for m > M.

  (The paper labels this C6a; there is no C6b.)
- C7: y_m ≥ 0.
- Dual objective: minimise 2Nλ₁ + C(n,2)Nλ₄ + 10β_aλ₆.
- Asymptotic parameter: a_n = √(R/(3n)) with R = n² − 14n + 32, valid for n ≥ 206. This is the source of the √n.

Observations:
- BHS quote Zémor's lemma in paraphrase only and use it only for coils of length ≥ 9.
- The paper states no upper bound for induced paths. Its reference list was not read.
- **Spectral hole constraint in BHS variables.** Lemma 4.2(c) for coils reads y_(n−1) + 2y_n ≤ 8(n−3)D/(n−6), with D = N − z. This is a valid constraint that BHS do not use.
  - For large n, C3 already gives y_(n−1) ≲ 3N/n, which is stronger than 8D in BHS's regime D ≍ N/√n once n ≳ 400.
  - At moderate n the new constraint might bind. Testing it is a small LP with an exact dual certificate, and is proposed for S035 (Task 4 there).
- **Component-length input replacing C3/C5.** A component-length inequality of linear strength is exactly Conjecture 5.1. It would make the √n mechanism unnecessary. Theorem 4.6 is quadratic, so added to the BHS LP it is dominated.

**Zémor 1997.** The original (Combinatorica 17(2)) was not read this session; only BHS's paraphrase was. Whether Lemma 3.2 holds for interior segments of snakes is **not decided**. The paraphrased statement is local, so an interior-segment version is plausible, but no proof was checked.

**Snevily's conjecture 3·2^(n−3) + 2 (Task 7).** Not resolved, because the source was not read.
- Snake edge counts s(6), s(7), s(8) = 26, 50, 98 equal 3·2^(n−3) + 2 exactly.
- Coil lengths c(6), c(7), c(8) = 26, 48, 96 equal it only at n = 6.
- If the conjecture concerns snakes measured in edges, it would predict s(9) ≤ 194, against the known 191 ≤ s(9) ≤ 240.

**Novelty status.**
- Theorems 1.3, 2.10 and 2.11, Lemma 4.1(b) and Theorem 4.6 were **not found in the sources read**: the S033 bibliography, BHS and Taylor, plus web searches for classifications of induced 2-regular half-size subgraphs and induced cycle partitions of hypercubes.
- The partition theorem (2.10) is elementary enough that it may be known in another language. A focused literature check is needed before any claim of novelty.
- The snake form of Corollary 4.7 is weaker than what Snevily-type local counting would give if it extends to paths. It is recorded as "not found in the sources read", not as new.

## 8. Failed and stalled routes; status of each task

| Task | Outcome | Exact barrier or reason |
|---|---|---|
| 1 Rigidity | **Done** (Theorem 2.11, every n ≥ 5) | n = 5, 6 use the complete enumeration for complement regularity. Lemma 1.2 allows r = 3 at q = 0 there, so no hand proof yet. The trace route was not needed. |
| 2 Stability, theorem route | **Quadratic stability proved** (Theorem 4.6); linear stability open (Conjecture 5.1) | §5.3: bad mass per unit deficit is ≈ 2n by an identity, and the pointwise spectral weight equals (r−2)/n + O(1/n). Each costs a factor n. The missing ingredient is Conjecture 5.2 (non-local √n-eigenvectors near non-standard blocks). |
| 2 Stability, barrier route | Partial: Q5 coil pairs give density 7/16 with all cycles of length 14 (C ≥ 7) | p(9) not decided. No rule-defined pairs beyond Q5 were built. |
| 3 Exterior spectral route | Lemma 4.1 is the quantitative form of S033 C3.2 | No "spectral Zémor lemma": diagonal weights are local (§5.3), so it would need non-local K-vectors. McKee–Smyth was not read; the cyclotomic-part question was not attempted. |
| 4 Zémor and BHS | BHS C1–C7 transcribed (§7); hole constraint identified | Zémor's original not read. The snake version of his lemma is undecided. |
| 5 Merge-loss constructions | Not attempted | Time went to Tasks 1–2. No new barrier. |
| 6 Existence of lim s(n)/2^n | Not attempted | No new barrier. |
| 7 Calibration, red-team | Done for every statement (§6, §4.6); Snevily's object unresolved | Source not read. |

**Specific failed or limited checks.**
- **Vacuous checks in the lifts.** The hypotheses of Lemma 4.3(a)–(c) are never met in the Q7/Q8 lifts: every relevant window there contains a bad vertex. So these lemmas are tested only in Q5.
  - (b) and (c) hold there only on standard octagons (1,920 instances each). On non-standard components they rest on the hand proof alone.
  - (a) was tested 11,520 times on non-standard components.
- **The Q6 enumeration of 2-regular sets with ≥ 30 vertices** (scratch `two_reg6.c`) hit the 4-minute cap and was stopped. Extending it needs owner approval.
  - It would decide whether C = 7 survives in Q6: a 30-vertex 2-regular set of Q6 with only non-standard long cycles would have Λ/D = 15.
  - Δ ≤ 2 duality at n = 6 is likewise open (the S033 Δ ≤ 2 enumeration of Q6 halves is not to be restarted without approval).
- **First charging count.** The first count in the session, f(r) ≤ n + r(n−3), gave the constant 88. It was replaced by the meeting lemma; see §9.

## 9. Corrections

1. **S033 Conjecture 2.6 is false as stated for n = 4.** Q4 has 180 induced 2-regular 8-vertex sets, and only 36 have a 2-regular complement. For n ≥ 5 it is now Theorem 2.11.
2. **Stability constant superseded within the session.**
   - The first version of Theorem 4.6 charged each bad vertex at most n + r(n−3) blocks. That gave Λ' ≤ 11[(8n³ − 34n² + 72)D/(n−6) + p(6n² − 14n + 7)], coil and snake deficits ≈ N/(88n²), and the first snake improvement at n = 15. Those numbers were in the checkpoint commit `1f10772`.
   - Lemma 4.5 gives the exact count (n − r) + C(r, 2) ≤ n + r(n−3), so the earlier statement is true but weaker. The current statement has constant 22, and the first snake improvement is at n = 13. Logs were regenerated.
3. **Software fixes during the session** (no effect on any result):
   - duality.py: the k = 1 test object was the parity class; it is now the edge split of Q2.
   - s034lib.cycle_order was rewritten as a plain walk with an assertion.
   - calibration.py: the first-improvement test was sd ≥ 1 instead of sd > 0.
   - stability_paths.py: the path constant 17p became 11p after recounting blocks.
   - rigidity.py: a duplicate "ALL CHECKS PASS" line was removed.
   - duality.py: "Theorem A" was renamed "Theorem 1.3".
4. **Provenance.** S031–S033 were on unmerged branches at the start. The S033 close (`607827d`) was merged into this branch (`d5cb3d8`) before any S034 work. `main` was not touched.

## 10. Status inventory and verification

**Proved by hand, every n.** Lemma 1.1; Lemma 1.2; Theorem 1.3; Corollary 1.4(a)–(d); Lemmas 2.1–2.8; Proposition 2.9; Theorem 2.10; Theorem 2.11 for n ≥ 7; Lemmas 4.1–4.3; Theorem 4.4; Lemma 4.5; Theorem 4.6; Corollary 4.7; Proposition 5.3.

**Computer-assisted.** These are complete enumerations of stated finite lists, each with an independent brute-force or rule-defined cross-check.
- Theorem 2.11 for n = 5, 6 (complement regularity).
- Corollary 1.4(e) (the n = 5 counterexample type).
- Corollary 2.12(a) (the Q4 counts).
- The Q5 constants of §5.1: max Λ/D = 7; 4,800 14-coils; 480 disjoint pairs; 16/3.

**Evidence.** The lift tables of §5.2 and §6.

**Conjectures.** 5.1 (linear stability, sharp constant 7 if true) and 5.2 (local weight); 5.2 implies 5.1.

**Reproduce.** `research/verification/s034/run_all.sh`. It is deterministic and takes about 5 minutes; 3.5 of those are the unchanged S033 Q6 exact-half enumeration. It writes `logs/` and `logs/SHA256SUMS`.

| script | checks | result |
|---|---|---|
| identities.py | Lemma 1.1: all subsets of Q4 (3,145,728 instances), fixed pseudo-random subsets of Q5, Q6 | pass |
| duality.py | Lemma 1.2, Theorem 1.3, spectrum relation: Q5 Δ ≤ 2 halves (1,476), Q6 2-regular halves (195), rule-defined k-regular halves k = 1..4, n ≤ 9 | pass |
| rigidity.py | §2: Q4 splits, families n = 5..8, enumeration = family (n = 5, 6), Lemmas 2.1–2.8, partition theorem (n = 3, 4, 5), single orbit | pass |
| stability.py | §4, 2-regular: all 26,237 2-regular sets of Q5, 18 lifts | pass |
| stability_paths.py | §4, Δ ≤ 2: 15,360 Q5 snakes, 1,476 halves, 960 lifted pairs | pass |
| barrier_data.py | §5 constants (Q5) and evidence (lifts) | evidence only |
| calibration.py | §6, exact arithmetic; Corollary 4.7 constants re-derived for 7 ≤ n < 200 | pass |
| two_reg.c | all 2-regular induced subgraphs of Q4 (237) and Q5 (26,237) | lists |
| ../s029/lf_count.c, ../s033/exact_half.c | unchanged earlier enumerators (snakes of Q5; exact halves of Q5, Q6) | lists |

Compute stayed within the S028/S032 rules. Everything is a small exhaustive check (n ≤ 5, or the stated Q6 half list), an explicit rule-defined object in Q7–Q9, or exact arithmetic. There was no snake or coil search, no SAT/ILP and no stochastic search. Nothing ran longer than about 4 minutes, and the one run that hit the cap was stopped.
