# S034 — Operation Long Cycles

Date: 19 December 2026. Branch `claude/modest-cray-ltsoex`. It started at `main` (`a0f9b14`), and the S033 close `607827d` (branch `claude/intelligent-feynman-1m1n9c`, with S031–S033) was merged into it before any work. Principal goal (owner, S032 close): general theory valid for every n. s(9) and the small cubes are calibration only.

Conventions: s(n) counts the **edges** of a longest induced path (snake) of Q_n, and c(n) is the length of a longest induced cycle (coil). Set sizes are **vertex** counts. N = 2^(n−1). For S ⊆ V(Q_n), T = V \ S is the exterior and D = N − |S| is the deficit. For a vertex x of either class:
- own(x) is the number of neighbours in x's class, and cross(x) = n − own(x). For x ∈ T these are r(x) and σ(x).
- e_k(x) = Σ over the cross neighbours u of (k − own(u)); e(x) = e_2(x).
- q(x) is the number of squares through x whose other three corners are in the other class.
- γ(x) is the number of y in x's class at Hamming distance 2 with exactly one common neighbour in x's class.
- A is Huang's signed adjacency matrix (A² = nI, every square negative). A_S and A_T are its principal blocks.

Nothing here alters the frozen S009 ≤ 240 proof, `formal/`, metadata, the Palomar package or `main`. No external contact was made and no data bank was downloaded. One arXiv paper (BHS 2610.36461) was read online for prior art.

## 0. Outcome

**Principal outcome.** S033's rigidity conjecture is now a theorem for every n ≥ 5, with a complete classification. The theorem is stable, with a polynomial constant. (U) is **not** proved. A constant-factor ("linear") stability statement would give (U); it is isolated as a conjecture, with exhaustive Q5 evidence that the constant 7 suffices there.

1. **Degree duality (all n).** Let S be an exact half (|S| = 2^(n−1)) with Δ(S) ≤ k and ‖A_S‖² ≤ c < n. If n > (k+1)(c − k), then Δ(T) ≤ k, and T is k-regular when S is. For Δ(S) ≤ 2 this holds from n = 7, and it fails at n = 5.
2. **Classification of 2-regular exact halves (all n ≥ 5).** Up to automorphisms of Q_n there are exactly two: the square half and the eight-cycle half H_n. Their number is 2C(n,2) + 24C(n,4). The proof splits in two:
   - a purely combinatorial *partition theorem* (if both classes are 2-regular, the split is a square or octagon split; every n ≥ 3);
   - degree duality, which makes the complement 2-regular for n ≥ 7. For n = 5, 6 this step uses the exhaustive S033 enumeration.
3. **Quadratic stability (all n ≥ 7).** For every S with Δ(S) ≤ 2 and p path components, the number Λ' of vertices on path components and on cycles other than 4-cycles and standard octagons satisfies Λ' ≤ 11[(8n³ − 34n² + 72)D/(n−6) + p(6n² − 14n + 7)]. Hence:
   - coils: c(n) ≤ 2^(n−1)(1 − 1/(88n²) + O(n^(−3)));
   - snakes: s(n) + 1 ≤ 2^(n−1)(1 − 1/(88n²) + O(n^(−3))).

   For coils this is far weaker than Byrnes–Harley–Spinu. For snakes (induced paths) no deficit bound beyond Huang's was found in the sources read (§7).

| # | Result | Status |
|---|---|---|
| L1.1 | Local identity: γ(x) = (own(x) − k)(n − own(x)) + e_k(x) + 2q(x), every S, x, k | proved by hand; brute force on all subsets of Q4, pseudo-random subsets of Q5, Q6 |
| L1.2 | Exact half with ‖A_S‖² ≤ c < n ⇒ r² + γ_T ≤ c·r at every exterior vertex | proved; checked on all Q5 Δ ≤ 2 halves and all Q6 2-regular halves |
| T1.3 | Degree duality: n > (k+1)(c−k) ⇒ Δ(T) ≤ k; k-regular S ⇒ k-regular T | proved by hand; rule-defined k-regular halves k = 1..4, n ≤ 9 |
| C1.4 | n ≥ 7: Δ(S) ≤ 2 exact halves have Δ(T) ≤ 2 and come in complementary pairs; 2-regular ⇒ 2-regular; unions of k-subcubes ⇒ k-regular complement (n > k). Fails at n = 5 ([12c 2p 1p 1p] has Δ(T) = 3) | proved; n = 5 example from S033 data |
| L2.1–L2.8 | Square rule, lateral transport, word rules, corners, next-but-one rule, no "abca", exceptional pairs, 4-periodicity | proved by hand; checked on every half, n = 5..8 |
| T2.10 | Partition theorem: a split of V(Q_n) into two 2-regular classes is a square split or an octagon split (n ≥ 3) | proved by hand (purely combinatorial); exhaustive n = 3, 4, 5 |
| T2.11 | Classification: for n ≥ 5 every 2-regular exact half is a square or octagon half (2C(n,2) + 24C(n,4) sets; two orbits). Resolves S033 Cj2.6 (which is false as stated for n = 4) | proved by hand for n ≥ 7; n = 5, 6 computer-assisted (complete enumeration) |
| L4.1 | Weight inequality: δ(x) := r² − 4r + γ_T(x) = (r−2)(n−2) − 4 + e(x) + 2q(x) ≤ n(n−4)w(x), Σ_T w = 2D | proved; checked on all 26,237 2-regular sets of Q5, all Q5 snakes, lifts |
| L4.2 | Bad exterior vertices: Σ_{r≥3}(r−2) ≤ 2n(n−4)D/(n−6); Σ_{r≤1}(2−r) ≤ 8(n−3)D/(n−6) + 2p | proved; checked on lifts in Q7, Q8 |
| T4.4 | Window lemma: a block of 6 consecutive vertices of a non-standard component has a bad exterior vertex within distance 2 (explicit set U_t) | proved by hand; checked (Q5 complete, lifts) |
| T4.5–T4.6 | Quadratic stability (statement 3 above) | proved by hand; checked on all data |
| Cj5.1 | Linear stability: Λ' ≤ C(D + p) for an absolute C; C = 7 in Q5 (exhaustive, equality at the 14-coils) | conjecture; would give (U) |
| §5 | Two disjoint induced 14-cycles in Q5, so 2-regular sets with all cycles of length 14 and density 7/16 exist in every Q_n | computer-assisted (bounded Q5 enumeration) + parity product |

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
