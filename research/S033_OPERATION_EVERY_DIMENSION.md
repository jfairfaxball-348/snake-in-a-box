# S033 — Operation Every Dimension

Date: 19 December 2026. Branch `claude/intelligent-feynman-1m1n9c`, started from `ba203f8` (the S032 close on `claude/happy-hamilton-h8w4gd`, with the owner's general-theory instruction in AGENTS.md). Principal goal: a general theory of snake-in-the-box valid for every n. s(9) and the small cubes are calibration only.

Conventions: s(n) counts the **edges** of a longest induced path (snake) of Q_n, and c(n) is the length of a longest induced cycle (coil). In this report, set sizes |S| are **vertex** counts: a snake with s vertices has s − 1 edges. N = 2^(n−1). For a vertex set S ⊆ V(Q_n), T is its complement (the exterior) and D = N − |S| is the **deficit**.

Nothing here alters the frozen S009 ≤ 240 proof, `formal/`, metadata, the Palomar package or `main`. No external contact was made and nothing was downloaded (Taylor's path files and published witnesses were not fetched).

## 0. Outcome

**Principal outcome.** (U) is not proved: no ε > 0 with s(n) ≤ (1/2 − ε)2^n is obtained. (L) is not improved: 17/48 stands. The session proves exact all-n structure theorems and two barrier theorems, which together say exactly what a proof of (U) must contain:

1. **Every inequality that does not see components is tight at 2^(n−1).** For every n ≥ 4 there is a 2-regular induced subgraph H_n of Q_n with exactly 2^(n−1) vertices: disjoint induced 8-cycles, whose complement is also a union of induced 8-cycles. Its exterior profile is uniform (S009 flag A). It satisfies every moment identity of a coil, and H_n minus one vertex satisfies every moment identity of a snake. It also satisfies the component-blind constraints of the Byrnes–Harley–Spinu LP (and the sub-LP on those constraints even allows z = N·2(n−1)/(2n−3) > N). So any proof of a constant below 1/2, or even of s(n) + 1 < 2^(n−1) − 1, must use connectivity or component length quantitatively. In the two existing LPs this is exactly BHS C3/C5 and S009's flag-A cut.
2. **The deficit is spectral and exterior-local.** For every S with Δ(S) ≤ 2 and n ≥ 5, the Huang-signed adjacency of each exterior component has its spectrum in [−2, 2] ∪ {±√n}. The deficit D equals the total multiplicity of √n over the exterior components. As a consequence, every exterior component is either cyclotomic (spectral radius ≤ 2, maximum degree ≤ 4) or contains a vertex of exterior degree ≥ √n. So (U) is equivalent to: every snake's exterior carries ≥ ε2^n eigenvalues √n.

| # | Result | Status |
|---|---|---|
| T1 | General-n moment identities (G1)–(G8), the local identity (L), and closed forms for snakes, coils and Δ ≤ 2 sets; the exterior excess identity Σ_T(r − 2) = 2(n−2)D + 2(E − s) | proved by hand; brute force on all subsets of Q3 and Q4, the 15,360 Q5 snakes, and H_4..H_7 |
| T2 | Eight-cycle half H_n (all n ≥ 4): exact half, 2-regular, complement 2-regular, uniform exterior type (σ,e,q,t,K) = (n−2,0,1,0,(2,2)) | proved by hand; checked n = 4..10 |
| C2.2–C2.3 | Component-blind barrier: H_n and H_n° satisfy all coil/snake identities; BHS C1, C2, C4 hold (C4 with equality), C3 and C5 fail; sub-LP optimum 2N(n−1)/(2n−3) > N | proved; exact arithmetic n = 13..40 |
| P2.5 | Long-component reduction: p(L) = lim π_n(L)/2^n exists; p(L)/2 ≤ b(L) ≤ 1/2; (U) ⟸ b(L) < 1/2 for some L; p(8) = 1, p(14) ≥ 7/8 | proved |
| Cj2.6 | Rigidity conjecture: a 2-regular induced subgraph with exactly 2^(n−1) vertices is all 4-cycles or all 8-cycles, and so is its complement | conjecture; exhaustive in Q5 (70 sets) and Q6 (195 sets through vertex 0) |
| T3 | Spectral complement theorem: ‖A_S‖² < n ⇒ spec(A_T) = −spec(A_S) ⊎ {±√n}^D | proved (CS decomposition; not claimed new); exact rank and numerical spectra checked |
| C3.1 | Deficit formula D = Σ_C mult_C(√n) over exterior components; (U) reformulated | proved; checked on all Q5 snakes in Q5 and on samples in Q7, Q8 |
| C3.2 | Exact half: A_T similar to −A_S, e(T) = e(S), Δ(T) ≤ ‖A_S‖² | proved; checked |
| C3.3 | Gap/dichotomy: every exterior component is cyclotomic or has λ_max = √n (so Δ(C) ≥ √n); for n ≥ 17 the two cases are told apart by maximum degree | proved; checked |
| C3.4 | 4-cycle rigidity: an exact-half 2-regular set made of 4-cycles has an exterior made of 4-cycles | proved; checked in Q5, Q6 |
| T3.5 | Complementary degree inequalities (CDI), order 1 and order 2; pointwise weight bounds; Σ_T (r − 4)_+ ≤ 2(n−4)D | proved; checked on all subsets of Q4 and all Q5 snakes |
| L3.6 | Exterior pieces: D ≥ Σ_i (λ(R_i) − 2)_+/(√n − 2) for vertex-disjoint R_i ⊆ T; D ≥ m for m pairwise non-adjacent pieces with λ > 2 | proved |
| P3.7 | Barrier: CDI with Zémor's heavy-vertex lemma gives only D ≥ (1 − o(1))s/(48n) | proved, conditional on Zémor's Lemma 3.2 as quoted; a barrier, not a new bound |
| T4 | Weighted isolated augmentation for all n ≥ 6: weights (1, n−5), σ(a) ≤ n−5, spacing as in S032 ⇒ |S| + |A| ≤ 2^(n−1) | proved by hand; exact integer check of all row ratios, n = 7..10 |
| P4.2 | Hamming cap: Theorem 4 can never certify a deficit above 2^n/(n+1); it is already too weak at n = 8 (29 needed, cap 28) and n = 9 (64 needed, cap 51) | proved |
| T5 | Layered joining lemma (Taylor's mechanism abstracted); upper limit: a layered construction over base Q_a has density ≤ (s(a+1)+1)/2^(a+1) | proved by hand |
| P5.3 | Taylor's tip scheme: conflict graph has clique number 3, is 4-colourable for m ≤ 7 and not for m = 8, hence not for any m ≥ 8. So five tips are necessary once m ≥ 8 | computer-assisted (complete backtracking, m ≤ 10) |
| §5.4 | Merge-loss calibration: density = 1/2 − l/16. Snevily's conjecture ⇔ l ≥ 2; Taylor l = 7/3; records Q7–Q9 at l = 2; s(6), s(7), s(8) = 3·2^(n−3) + 2 | exact arithmetic |

## 1. General-n moment identities

**Setting.** S ⊆ V(Q_n) is arbitrary, s = |S|, E = e(S), deg = deg_S, W = Σ_{v∈S} C(deg v, 2) (cherries). The squares (2-faces) of Q_n number C(n,2)2^(n−2). F_j counts the squares with exactly j corners in S, and F_2 = F2adj + F2opp splits by whether the two S-corners are adjacent. For x ∈ T:
- σ(x) = |N(x) ∩ S| and r(x) = n − σ(x) = deg_T(x);
- t(x) = squares through x with all corners in T;
- q(x) = squares through x whose other three corners are in S;
- e(x) = Σ_{u ∈ N(x)∩S} (2 − deg u);
- K(x) = multiset of r(y) over y ∈ N(x) ∩ T;
- M(x) = (r − 2)(r − 3) − t.

These are the S009 flag variables, now in arbitrary n and for arbitrary S.

**Theorem 1.** For every n and every S ⊆ V(Q_n):

- (G1) Σ_T σ = ns − 2E.
- (G2) Σ_T C(σ,2) = 2F2opp + F3, and W = F3 + 4F4.
- (G3) Σ_T t = 4F0, and Σ_T C(r,2) = 4F0 + F1.
- (G4) (n−1)E = F2adj + 2F3 + 4F4; F1 + 2F2 + 3F3 + 4F4 = s·C(n,2); Σ_j F_j = C(n,2)2^(n−2).
- (G5) Σ_T C(σ,2) = n(n−1)s − n(n−1)2^(n−2) + 2F0 − 2(n−1)E + W − 2F4.
- (G6) Σ_T M = 2^(n−1)(n² − 9n + 12) − s(n² − 9n + 6) + 2W − 4F4 − 8E.
- (G7) Σ_T e = Σ_{v∈S} (2 − deg v)(n − deg v).
- (G8) Σ_T q = F3.
- (L) At every x ∈ T: 2q = ΣK − r(n + 1 − r) + 2σ − e − 2t.

*Proof.*
- (G1): both sides count S–T edges.
- (G2): Σ_T C(σ,2) counts pairs (x, {u,u'}) with x ∈ T and u, u' ∈ N(x) ∩ S. Each such pair spans a unique square {x, u, u', y}. A square is counted at each T-corner whose two square-neighbours are in S: twice for F2opp (both T-corners), once for F3 (the sole T-corner), never for any other occupancy. Similarly W counts S-corners whose two square-neighbours are in S: one per F3 square, four per F4 square.
- (G3): the same argument with T in place of S. An all-T square is counted at 4 corners; an F1 square only at the T-corner opposite its S-corner.
- (G4): each S-edge lies in n − 1 squares, and a square contains 1, 2 or 4 S-edges according as it is F2adj, F3 or F4. The other two identities count incidences and squares.
- (G5): substitute (G4) into the incidence identity. Writing Q = C(n,2)2^(n−2) and eliminating F1 with Σ F_j = Q gives F2opp = sC(n,2) − Q + F0 − (n−1)E + F4. Hence Σ_T C(σ,2) = 2F2opp + F3 = 2sC(n,2) − 2Q + 2F0 − 2(n−1)E + 2F4 + (W − 4F4).
- (G6): C(n−σ,2) = C(n,2) − (n−1)σ + C(σ,2) gives (r−2)(r−3) = (n² − 5n + 6) − 2(n−3)σ + 2C(σ,2). Sum over T using |T| = 2^n − s, (G1), (G5) and (G3). The 2^n-terms give 2^(n−1)(n² − 9n + 12), the s-terms −s(n² − 9n + 6) and the E-terms −8E. F0 cancels.
- (G7), (G8): reorder the sums. Each u ∈ S has n − deg u exterior neighbours, and each F3 square has exactly one T-corner.
- (L): let R = N(x) ∩ T and U = N(x) ∩ S. For y = x ⊕ e_i ∈ R, r(y) = 1 + #{j ≠ i : x ⊕ e_i ⊕ e_j ∈ T}. Group by the square {x, a = x⊕e_i, b = x⊕e_j, c = x⊕e_i⊕e_j}. Its contribution to ΣK − r is [c ∈ T]([a ∈ T] + [b ∈ T]): 2t from the TT squares, plus the mixed squares (one of a, b in T) with c ∈ T. There are rσ mixed squares, and Σ_{u∈U} deg u = #(mixed squares with c ∈ S) + 2q. Here e = 2σ − Σ_U deg. So ΣK = r + 2t + rσ − (2σ − e) + 2q, which rearranges to (L) since σ = n − r. ∎

**Corollary 1.1 (closed forms).**
- Snake (induced path, s ≥ 2 vertices; E = s − 1, W = s − 2, F4 = 0):
  - Σ_T M = (n² − 9n + 12)(N − s) + 4;
  - Σ_T C(σ,2) = (n² − 3n + 3)s − n(n−1)2^(n−2) + 2n − 4 + 2F0.
- Coil (s ≥ 6): Σ_T M = (n² − 9n + 12)(N − s).
- Δ(S) ≤ 2 with p path components of ≥ 2 vertices, i isolated vertices and F4 four-cycle components: E = s − p − i, W = s − 2p − i, and Σ_T M = (n² − 9n + 12)(N − s) + 4p + 6i − 4F4.

At n = 9 the snake form is S009's Σ M = 3076 − 12s. For coils, Σ_T C(σ,2) = (n² − 3n + 3)s − C(n,2)N + 2F0. This is BHS's constraint C4 with the slack 2F0 ≥ 0 made explicit: their constant n² − 3n + 3 is exactly the coefficient here.

**Corollary 1.2 (exterior excess identity).** Σ_T (r − 2) = 2(n − 2)D + 2(E − s). In particular it equals 2(n−2)D − 2 for snakes, 2(n−2)D for coils and 2(n−2)D − 2(p + i) for Δ ≤ 2 sets.
*Proof.* Σ_T r = n|T| − Σ_T σ = 2nD + 2E by (G1), and |T| = s + 2D. ∎

So the deficit is *exactly* the excess exterior degree over 2, divided by 2(n−2). Any proof of (U) is a proof that exterior degrees exceed 2 by Θ(n) on average.

Verification: `moments.py`. It checks (G1)–(G8) and (L) on all 256 subsets of Q3 and all 65,536 of Q4; the Δ ≤ 2 closed forms on all 15,627 Δ ≤ 2 subsets of Q4; every identity and the snake closed form on the 15,360 14-vertex snakes of Q5; and H_4..H_7. 0 failures.

## 2. The eight-cycle half and the component-blind barrier

**Definition.** In Q4, let C be the induced 8-cycle 0000, 0001, 0011, 0111, 1111, 1110, 1100, 1000 (prefix/suffix words) and C' = Q4 \ C. For n ≥ 4 write vertices of Q_n as (w, u) with w ∈ Q4, u ∈ Q_(n−4), and put
H_n = {(w, u) : w ∈ C if |u| is even, w ∈ C' if |u| is odd}.

**Theorem 2.** For every n ≥ 4:
(i) |H_n| = 2^(n−1). Both H_n and T_n = V \ H_n are induced 2-regular subgraphs, and every component of each is an induced 8-cycle; there are 2^(n−4) components on each side.
(ii) Every exterior vertex x ∈ T_n has σ = n − 2, r = 2, e = 0, q = 1, t = 0 and K = (2,2). In S009's notation this is flag A = (r,e,q,t) = (2,0,1,0).

*Proof.*
(i) C' is also an induced 8-cycle: it consists of the words that are neither prefix-ones nor suffix-ones. Each vertex of C has exactly two neighbours in C, and likewise for C'. A vertex (w,u) has Q4-neighbours (w', u) in its own layer and neighbours (w, u') with |u'| of the other parity. Since C ∩ C' = ∅, (w,u') ∉ H_n whenever (w,u) ∈ H_n. So H_n is the parity product of (C, C') (S030 L2.9): its components are the copies C × {u} (|u| even) and C' × {u} (|u| odd). T_n is the parity product of (C', C).
(ii) Take x = (w,u) ∈ T_n with |u| even, so w ∈ C'. The odd case is the same with C and C' exchanged.
- **Degrees.** x has two own-layer T-neighbours (the C'-neighbours of w) and two own-layer H-neighbours (its C-neighbours). Its n − 4 lateral neighbours (w, u ⊕ e_k) lie in odd layers, where H = C' × {·}, so they are all in H. Hence r = 2 and σ = n − 2. Every S-vertex has degree 2, so e = 0. Every T-vertex has r = 2, so K = (2,2).
- **Squares through x.** There are three kinds.
  - (α) Own-layer squares, i.e. Q4-squares through w with occupancy given by C.
  - (β) Mixed squares {(w,u), (w⊕e_i,u), (w,u⊕e_k), (w⊕e_i,u⊕e_k)}. They have occupancy (T, H, H, T) if w⊕e_i ∈ C, and (T, T, H, H) if w⊕e_i ∈ C'.
  - (γ) Lateral squares {(w,u), (w,u⊕e_k), (w,u⊕e_l), (w,u⊕e_k⊕e_l)}, with occupancy (T, H, H, T).
- **q and t.** No square of type (β) or (γ) has three S-corners or four T-corners, so q and t come from (α) only.
  - t(x) = 0: the square spanned by the two C'-neighbours a, b of w cannot close in C'. If it did, a and b would both have the neighbours w and a ⊕ b ⊕ w in C', and C' would be a 4-cycle.
  - q(x) = 1: this is the finite Q4 fact (F) that the square spanned by the two C-neighbours of any w ∈ C' closes in C. The same holds with C and C' exchanged. Example: for w = 0010, the C-neighbours are 0011 and 0000, and the fourth corner 0001 ∈ C.
∎

Fact (F) concerns the 16 vertices of Q4 and was checked exhaustively. `barrier.py` (a)–(b) verifies the whole theorem for n = 4..10, covering both layer parities.

**Corollary 2.1 (snake model).** H_n° = H_n minus one vertex has 2^(n−1) − 1 vertices, exactly two vertices of degree 1 and all others of degree 2, no 4-cycles, and one path component. So it satisfies every identity of Corollary 1.1 for a snake with s = 2^(n−1) − 1. Here p = 1 counts the 7-vertex path; the other components are 8-cycles, with W and E as for a snake. *Proof:* removing a vertex of an 8-cycle leaves a 7-vertex path and lowers E by 2 and W by 3, which matches E = s − 1 and W = s − 2. ∎

**Corollary 2.2 (BHS).** We transcribe Byrnes–Harley–Spinu's constraints from arXiv 2610.36461; C6 and C7 were not transcribed and must be re-checked against the paper. Variables: y_m is the number of exterior vertices with m coil-neighbours, z the coil length, N = 2^(n−1).
- C1: Σ y_m = 2N − z.
- C2: Σ m y_m = (n−2)z.
- C3 (connectivity): (n−1)y_(n−1) + 4y_(n−2) − y_(n−3) ≤ 2z.
- C4: (n² − 3n + 3)z − Σ C(m,2) y_m ≤ C(n,2)N.
- C5 (Zémor Lemma 3.2): 8 Σ_{m ≤ ⌊3n/4⌋} m y_m ≥ z.

At H_n (z = N, y_(n−2) = N): C1 and C2 hold, C4 holds with equality (F0 = 0), C3 fails (4N > 2N) and C5 fails (left side 0). Moreover the sub-LP {C1, C2, C4, 0 ≤ m ≤ n−1} has optimum z* = N·2(n−1)/(2n−3) > N. If m = n is admitted, the optimum is nN/(n−1).
*Proof.* H_n is 2-regular, so (G1) and (G5) are the coil forms, and F0 = 0 because t ≡ 0. For the sub-LP: C(m,2) is convex, so for fixed Σ y and Σ m y the left side Σ C(m,2) y_m of C4 is maximised by a two-point distribution on {0, n−1}. C1 and C2 force y_(n−1) = (n−2)z/(n−1) and y_0 = 2N − z − y_(n−1) ≥ 0, i.e. z ≤ 2N(n−1)/(2n−3). C4 then reads z(n² − 2n + 2)/2 ≤ C(n,2)N, i.e. z ≤ n(n−1)N/(n² − 2n + 2). This is the weaker condition for n ≥ 5. Exact feasibility at z* is checked for n = 13..40 (`barrier.py` (c)). ∎

**Corollary 2.3 (component-blind barrier).** Let 𝓘 be any family of inequalities in s, E, W, the F_j and the multiset of exterior profiles (σ, r, e, q, t, K, and any further statistic of the radius-2 ball). Suppose 𝓘 holds for every induced subgraph S of Q_n of maximum degree 2 with degree sequence (2^s) (respectively 1², 2^(s−2) and no 4-cycles). Then 𝓘 cannot prove c(n) < 2^(n−1) (respectively s(n) + 1 < 2^(n−1) − 1). Any proof of a bound below Huang's 2^(n−1) by more than one vertex, and a fortiori of a constant below 1/2, must use connectivity of S or the length of its components.
*Proof.* H_n (respectively H_n°) is such a subgraph, of that size. All radius-2 statistics of its exterior vertices are those of a set with the stated degree sequence. ∎

This explains both existing LP proofs. BHS reach 1 − Θ(1/√n) only through C3 (closure: a closed sub-configuration must be the whole coil) and C5 (Zémor's lemma, which needs coil length ≥ 9). S009's flag-A cut, Σ A ≤ 2 at n = 9, comes from "an e = q = 0 or q = 1 degree-2 exterior vertex forces a closed component or an 8-cycle". In H_n, *every* exterior vertex is flag A, and the 8-cycles are exactly the closed components that S009 excludes by connectivity.

### 2.4 Long-component reduction

For L ≥ 1, let β_n(L) be the maximum |H| over induced subgraphs H ⊆ Q_n with Δ(H) ≤ 2 and every component of ≥ L vertices. Let π_n(L) be the maximum |A| + |B| over disjoint pairs of such subgraphs (adjacency between A and B allowed).

**Proposition 2.5.**
(a) π_(n+1)(L) ≥ 2π_n(L). So π_n(L)/2^n is non-decreasing, and p(L) = lim π_n(L)/2^n ∈ (0, 1] exists.
(b) π_(n−1)(L) ≤ β_n(L) ≤ min(π_n(L), 2^(n−1)). Hence b(L) = limsup β_n(L)/2^n satisfies p(L)/2 ≤ b(L) ≤ 1/2.
(c) s(n) + 1 ≤ β_n(L) whenever L ≤ s(n) + 1. So (U) follows if b(L) < 1/2 for some finite L, and this requires p(L) < 1.
(d) p(8) = 1 (from (C, C') in Q4), so β_n(8) = 2^(n−1) for n ≥ 5. Also p(L) ≥ 7/8 for L ≤ 14 (two disjoint 14-vertex snakes of Q5, S030), so b(14) ≥ 7/16.
*Proof.*
(a) From (A, B) in Q_n, the pair A' = A×{0} ∪ B×{1}, B' = B×{0} ∪ A×{1} in Q_(n+1) consists of disjoint sets with Δ ≤ 2 and components ≥ L. The lateral edges join A×{0} to A×{1}, which lie in different sets. The density is bounded by 1.
(b) For the lower bound, take the parity product of a pair with j = 1: (w,0) for w ∈ A and (w,1) for w ∈ B, which has no lateral edges inside. The upper bound takes B = ∅, together with Huang for n ≥ 5.
(c) A snake is a single component.
(d) is direct. ∎

So bounded-length component arguments can prove (U) only if p(L) < 1 for some L. The first open case is L = 9.

**Conjecture 2.6 (exact-half rigidity).** For every n ≥ 4, every 2-regular induced subgraph of Q_n with exactly 2^(n−1) vertices consists entirely of 4-cycles or entirely of 8-cycles, and its complement is 2-regular of the same type.

Evidence (complete enumeration, `exact_half.c`, sets through vertex 0):
- Q5: 70 sets, of which 10 are [4c⁴] and 60 are [8c²].
- Q6: 195 sets, of which 15 are [4c⁸] and 180 are [8c⁴].
- In every case the complement is 2-regular of the same type (`spectral.py` (f)).

With Δ ≤ 2 instead of 2-regular, the exact half is not rigid. Q5 has [12c 2p 1p 1p] (240 sets) and [7p 7p 1p 1p] (480 sets); the full list is in `logs/exact_half_q5_deg2.log`. So rigidity is a property of 2-regularity (coils), not of Δ ≤ 2. Corollary 3.4 proves the 4-cycle half of the complement statement.

What a stability version would give: if 2-regular sets with all cycles of length ≥ 10 had at most (1/2 − ε)2^n vertices, then (U) would hold for coils. The data are consistent with this, but nothing is proved.

## 3. The spectral complement theorem

A = A_n is Huang's signed adjacency matrix: A_1 = [[0,1],[1,0]], A_n = [[A_(n−1), I],[I, −A_(n−1)]]. The edge {v, v ⊕ 2^i} has sign (−1)^popcount(v >> (i+1)). A is symmetric with A² = nI, and every square of Q_n has sign product −1. For S ⊆ V write A = [[A_S, B], [Bᵀ, A_T]]. Then A² = nI gives
(1) A_S² + BBᵀ = nI,  (2) A_S B + B A_T = 0,  (3) BᵀB + A_T² = nI.

**Theorem 3.** Suppose ‖A_S‖² < n. Then |S| ≤ 2^(n−1), and spec(A_T) = −spec(A_S) ⊎ {+√n}^D ⊎ {−√n}^D with D = 2^(n−1) − |S|. Moreover rank(A_T² − nI) = |S|.
*Proof.* By (1), BBᵀ = nI − A_S² is positive definite, so B has full row rank |S| ≤ |T|; this is Huang's theorem in contrapositive form. Let K = ker B ⊆ ℝ^T, of dimension |T| − |S| = 2D.
- For k ∈ K, (2) gives B A_T k = −A_S B k = 0, so A_T K ⊆ K, and by (3) A_T² = nI on K. Since tr A_T = 0 = tr A_S, the eigenvalues ±√n on K have equal multiplicity D.
- On K^⊥ = range Bᵀ: if A_S v = μv, then the transpose of (2) gives A_T Bᵀv = −Bᵀ A_S v = −μ Bᵀv. Also ⟨Bᵀv, Bᵀv'⟩ = vᵀ(nI − A_S²)v'. So Bᵀ maps an orthonormal eigenbasis of A_S to an orthogonal, nonzero eigenbasis of A_T on K^⊥ with eigenvalues −μ.
∎

This is the CS decomposition of the involution A/√n, specialised to principal blocks. It is not claimed as new.

**Corollary 3.1 (deficit formula).** If ‖A_S‖ ≤ 2 (e.g. Δ(S) ≤ 2) and n ≥ 5, then every eigenvalue of A_T lies in [−2, 2] ∪ {±√n}. Since A_T is block-diagonal over the components C of T[T], each A_C has spectrum in [−2,2] ∪ {±√n}, and
  2^(n−1) − |S| = Σ_C mult(√n, A_C).
Equivalently, D = dim(E_+ ∩ ℝ^T), where E_+ is the √n-eigenspace of A_n: D is the dimension of the space of Huang eigenvectors vanishing on S.
**So (U) holds iff there is ε > 0 such that every snake's exterior has ≥ ε2^n eigenvalues equal to √n** (equivalently, > 2).
*Proof.* The first part is Theorem 3, since ‖A_S‖ ≤ 2 < √n. For the second: f supported on T has A f = √n f iff B f = 0 and A_T f = √n f, and those are exactly the √n-eigenvectors of A_T, by the proof of Theorem 3. ∎

**Corollary 3.2 (exact half).** If |S| = 2^(n−1) and ‖A_S‖² < n, then B is invertible and A_T = −B^(−1) A_S B. So A_T² and A_S² are isospectral, e(T) = e(S) (traces of the squares), and Δ(T) ≤ ‖A_S‖², since deg_T(x) = (A_T²)_xx ≤ ‖A_T‖² = ‖A_S‖². ∎

**Corollary 3.3 (gap and dichotomy).** Let Δ(S) ≤ 2 and n ≥ 5. Every component C of the exterior satisfies exactly one of:
(a) C is cyclotomic, i.e. the signed graph has spectral radius ≤ 2. Then Δ(C) ≤ 4, and mult(√n, A_C) = 0.
(b) λ_max(A_C) = √n. Then Δ(C) ≥ ⌈√n⌉ and C contributes ≥ 1 to D.
In particular:
- no exterior component has maximum degree in [5, √n);
- any component containing a vertex of exterior degree ≥ 5 is of type (b);
- for n ≥ 17 the type is decided by the maximum degree alone (≤ 4 or ≥ √n > 4).
Hence D ≥ #{exterior components containing a vertex of exterior degree ≥ 5}.
*Proof.* By Corollary 3.1, λ_max(A_C) ∈ [0, 2] ∪ {√n}, and the spectrum of a bipartite signed graph is symmetric. A vertex x ∈ C of degree d spans an induced star K_(1,d), which is a tree, so its signing is irrelevant and λ = √d. Interlacing gives λ_max(A_C) ≥ √d, so d ≥ 5 forces case (b). In case (b), √n = λ_max(A_C) ≤ λ_max(|A_C|) ≤ Δ(C). ∎

McKee and Smyth (2007, quoted from memory, not re-read) classify the connected cyclotomic signed graphs: they are the subgraphs of the toroidal tessellations T_(2k), the signed cycles C_(2k)^(++) and C_(2k)^(+−), S_14 and S_16, where S_16 is Huang's signed Q4. So for n ≥ 17, every exterior component of a snake is either a subgraph of one of these maximal cyclotomic signed graphs or contains a vertex of exterior degree ≥ √n.

**Corollary 3.4 (4-cycle rigidity).** If S is 2-regular, |S| = 2^(n−1), n ≥ 3, and every component of S is a 4-cycle, then T is 2-regular and every component of T is a 4-cycle.
*Proof.* Each component of S is a square with sign product −1, so its signed adjacency has eigenvalues ±√2 and ‖A_S‖² = 2 < n. By Corollary 3.2, A_T has eigenvalues ±√2 only. Hence deg_T(x) = (A_T²)_xx ≤ 2, and e(T) = e(S) = |S| = |T| forces T to be 2-regular.
Next, (A_T⁴)_xx = deg_T(x)² + γ_T(x), where γ_T(x) counts the y ∈ T at distance 2 from x with exactly one common T-neighbour. The two-path contributions cancel at a y with two common T-neighbours, because squares are negative. Since (A_T⁴)_xx ≤ ‖A_T‖⁴ = 4, we get γ_T ≡ 0. If x has T-neighbours a, b and a' is the other T-neighbour of a, then γ_T(x) = 0 means a' has a second common T-neighbour with x, which must be b. So x, a, a', b is a 4-cycle. ∎

The 8-cycles of H_n are balanced (‖A_{H_n}‖² = 4, observed in Q5 and Q6), so Corollary 3.2 gives only Δ(T) ≤ 4 there. The 8-cycle case of Conjecture 2.6 is open.

**Theorem 3.5 (complementary degree inequalities).** Let ‖A_S‖² ≤ c < n. Let P_K be the orthogonal projection onto K, put w(x) = ‖P_K e_x‖² (x ∈ T), and let g be non-decreasing on [0, n]. Then:
(i) Σ_T w = 2D and 0 ≤ w(x) ≤ r(x)/n.
(ii) g(c)(1 − w(x)) + g(n)w(x) ≥ g(A_T²)_xx ≥ g(0)(1 − w(x)) + g(n)w(x). With g(λ) = λ this gives w(x) ≥ (r(x) − c)_+/(n − c).
(iii) (CDI) Σ_T (g(c) − g(A_T²)_xx)_+ ≤ Σ_S (g(c) − g(A_S²)_vv). In particular:
  - Σ_T (c − r)_+ ≤ Σ_S (c − deg_S);
  - Σ_T (c² − r² − γ_T)_+ ≤ Σ_S (c² − deg_S² − γ_S);
  - equivalently to the first, Σ_T (r − c)_+ ≤ 2(n − c)D.
For snakes (c = 4): Σ_T (4 − r)_+ ≤ 2s + 2, i.e. 4n_0 + 3n_1 + 2n_2 + n_3 ≤ 2s + 2 with n_j = #{x ∈ T : r = j}, and Σ_T (r − 4)_+ ≤ 2(n − 4)D. For coils the right-hand sides are 2s and 2(n−4)D.
*Proof.* K is A_T-invariant, so g(A_T²) = Q g(A_T²) Q + g(n) P_K with Q = I − P_K. On K^⊥ the eigenvalues of A_T² lie in spec(A_S²) ⊆ [0, c].
(ii) follows by evaluating the diagonal entry at e_x. (i) follows from tr P_K = 2D and r = (A_T²)_xx ≥ n w(x).
(iii) The matrix Q(g(c) − g(A_T²))Q is positive semidefinite, with trace Σ_S (g(c) − g(A_S²)_vv) (the same eigenvalues as g(c) − g(A_S²)). Its diagonal entries are g(c) − g(A_T²)_xx + (g(n) − g(c))w(x) ≥ (g(c) − g(A_T²)_xx)_+.
The order-2 form uses (A²)_xx = deg² + γ, where γ counts the open distance-2 pairs, by the negativity of squares. The equivalence uses Corollary 1.2. ∎

How much the CDI adds: for snakes, (G1) alone gives Σ_T (r − 4)_+ ≤ 2(n−4)D + (n − 4)(n_1 + 2n_0 − 2)/(n − 2). The order-1 CDI removes the second term, i.e. it controls the exterior vertices of degree ≤ 1. At H_n the CDI is tight: Σ_T (4 − r)_+ = 2|T| = Σ_H (4 − deg).

**Lemma 3.6 (exterior pieces).** Let ‖A_S‖ ≤ 2 and n ≥ 5, and let R_1, …, R_m ⊆ T be vertex-disjoint. Then D ≥ Σ_i (λ_max(A_(R_i)) − 2)_+/(√n − 2). If the R_i are pairwise non-adjacent and each has λ_max > 2, then D ≥ m.
*Proof.* Let f_i be a unit top eigenvector of A_(R_i), extended by 0. Then f_iᵀ A_T f_i = λ_i ≤ √n‖P_+ f_i‖² + 2(1 − ‖P_+ f_i‖²), where P_+ projects onto the √n-eigenspace of A_T (rank D). The f_i are orthonormal, so Σ‖P_+ f_i‖² ≤ D. In the non-adjacent case, A_(∪R_i) = ⊕ A_(R_i) has ≥ m eigenvalues > 2, so by interlacing A_T does too, and these equal √n. ∎

**Proposition 3.7 (barrier for trace-level spectral arguments).** Assume Zémor's Lemma 3.2 as quoted by BHS: every 7-edge segment of a coil of length ≥ 9 contains a vertex with an exterior neighbour of exterior degree ≥ n/4. Then for coils, Theorem 3.5 gives D ≥ (1 − o(1)) s/(48n). We do not claim the constant is optimal; the point is the order s/n.
*Proof of the bound.* Split the coil into ⌊s/8⌋ disjoint 8-vertex blocks. Each block has a heavy exterior neighbour, and a heavy vertex has σ ≤ 3n/4 S-neighbours, so it serves at most 3n/4 blocks. That gives ≥ s/(6n) − O(1) distinct heavy vertices, each contributing (r − 4)_+ ≥ n/4 − 4 to Σ_T (r − 4)_+ ≤ 2(n − 4)D. ∎
This is order N/n, like Snevily's and Lukito's bounds and weaker than Zémor's N/√n. Zémor and BHS get √n from a second-moment (two-parameter) optimisation over the heavy-vertex distribution, which trace inequalities do not see. For (U), the spectral route needs Θ(2^n) exterior components of type (b), or components with large multiplicity of √n, and local lemmas of constant scale cannot supply that.

Verification: `spectral.py`.
- (a) A_n² = nI for n ≤ 8.
- (b)–(d) on all 65,536 subsets of Q4: the 33,867 with ‖A_S‖² < 4 satisfy the spectrum relation, both CDIs and the exact-half degree bound. CDI-1 is tight in 18,395.
- On all 15,360 Q5 snakes: both CDIs, with minimum slack 4 and 32, and exact rank(A_T² − 5I) = 14 on 240 of them.
- (e) Per-component spectra, the deficit formula and the gap corollary on all Q5 snakes in Q5, and on 240 each placed in Q7 and Q8, where the exterior is one component with multiplicity 50 and 114.
- (f) Corollary 3.4 and the rigidity data on all exact-half 2-regular sets of Q5 and Q6.
- 0 failures. Norms are floating point. Only the classification ‖A_S‖² < n and the tolerance 1e−7 depend on it, and the ranks are exact.

## 4. Huang-square augmentation in general n

Recall the S031 criterion. For H ⊆ V(Q_n), let Γ_H join the distance-2 pairs of H that have exactly one common H-neighbour, and M = D_H + A(Γ_H). Then |H| > 2^(n−1) implies ρ(M) ≥ n, because |A_H²| = M entrywise.

**Theorem 4 (weighted isolated augmentation, all n ≥ 6).** Let S be a snake of Q_n, and A ⊆ T with:
- (i) σ(a) ≤ n − 5 for every a ∈ A;
- (ii) d(a, a') ≥ 3 for distinct a, a' ∈ A;
- (iii) the S-neighbours of distinct elements of A are at path distance ≥ 3 along S.
With weights 1 on S and w = n − 5 on A, every row ratio (Mw)_v/w_v of M = D_H + A(Γ_H), H = S ∪ A, is ≤ n − 1. Hence ρ(M) ≤ n − 1 < n, and |S| + |A| ≤ 2^(n−1).
*Proof.* By (ii), A is independent and no two elements share a neighbour or are Γ-adjacent. By (iii), each v ∈ S has ≤ 1 A-neighbour. Let p2(v) ≤ 2 be the number of S-vertices at path distance 2 from v.
- **a ∈ A.** deg_H(a) = σ. The Γ-neighbours of a are the S-vertices y reached from a through exactly one S-neighbour u, with y a path-neighbour of u. There are 2σ − e such pairs (u, y), and each q-square at a merges two of them, so there are 2σ − e − 2q Γ-neighbours. Hence row(a)/w = σ + (2σ − e − 2q)/w ≤ (n − 5) + 2 = n − 3.
- **u ∈ N_S(a).** deg_H(u) = deg_S(u) + 1. The Γ-neighbours of u are: the path-distance-2 vertices, except the q_u that also lie in N(a); and the other S-neighbours of a, except those q_u at path distance 2. No a' ≠ a is a Γ-neighbour: a common neighbour would be an S-neighbour of a' path-adjacent to u, contradicting (iii). So row(u) = deg_S(u) + p2(u) + σ − 2q_u ≤ 4 + (n − 5) = n − 1.
- **v ∈ S with no A-neighbour.** row(v) = deg_S(v) + p2(v) + w·[v has a Γ-neighbour in A]. There is at most one such a', since two would put S-neighbours of distinct elements of A at path distance 2. So row(v) ≤ 4 + w = n − 1.
Collatz–Wielandt gives ρ(M) ≤ max (Mw)_v/w_v ≤ n − 1. ∎

For n = 9, Theorem 4 is S032 T4.5 with weight 4 instead of 2, for the same range σ ≤ 4. Taking σ = n − 4 is sharp for this weighting: the probe in `huang_general.py` reaches ratio 7 = n at n = 7.

**Proposition 4.2 (Hamming cap).** Condition (ii) makes A a binary code of minimum distance 3, so |A| ≤ 2^n/(n + 1). Theorem 4 can therefore never certify a deficit larger than 2^n/(n+1) = 2N/(n+1), i.e. a density better than 1/2 − 1/(n+1). It already falls short of the truth at n = 8 and n = 9:
- excluding a 100-vertex snake of Q8 (s(8) ≤ 98) would need |A| ≥ 29 > ⌊256/9⌋ = 28;
- excluding a 193-vertex snake of Q9 (s(9) ≤ 191) would need |A| ≥ 64 > ⌊512/10⌋ = 51 (compare S032 C4.6). ∎

Isolated augmentation is thus capped at order 2^n/n. Even that cap is unreachable from known local lemmas: greedy selection among Zémor's heavy vertices is blocked by (ii)–(iii) at polynomial rate in n. Lemma 3.6 and Corollary 3.3 replace augmentation by exterior pieces, which need no spacing condition beyond lying in different components. That is the form to pursue.

Verification: `huang_general.py`. Every 8th Q5 snake was placed in Q_n for n = 7..10, with all single additions of σ ≤ n − 5 (19,096 / 32,692 / 34,560 / 34,560) and 1,920 greedy families per n. All row ratios were compared exactly with n·w_v. 0 failures, maximum ratio n − 1.

## 5. Constructions: layered joining

**Theorem 5 (layered joining lemma).** Let n = a + m, view Q_n as Q_a × Q_m, and let y_0, …, y_(2^m − 1) be the reflected Gray code of Q_m. Let P_i be induced paths of Q_a such that:
- (J1) for each i, P_i and P_(i+1) share exactly one vertex z_i, which is an end of both, with P_i running from z_(i−1) to z_i;
- (J2) whenever y_i ~ y_j in Q_m and |i − j| ≥ 2, V(P_i) ∩ V(P_j) = ∅.
Then ⋃_i P_i × {y_i}, joined by the edges (z_i, y_i)(z_i, y_(i+1)), is an induced path of Q_n with Σ_i |P_i| vertices.
*Proof.* Two vertices (v, y_i), (v', y_j) are adjacent iff (y_i = y_j and v ~ v') or (v = v' and y_i ~ y_j). Inside a layer only path edges occur, because P_i is induced. Across layers, v ∈ P_i ∩ P_j with y_i ~ y_j forces |i − j| = 1 by (J2), and then v = z_(min(i,j)) by (J1). These are exactly the joining edges. ∎

**Proposition 5.2 (upper limit of layering).** In any configuration satisfying (J1), P_i × {0} ∪ P_(i+1) × {1} is an induced path of Q_(a+1), so |P_i| + |P_(i+1)| ≤ s(a+1) + 1. Summing over the pairs (0,1), (2,3), … gives Σ|P_i| ≤ 2^(m−1)(s(a+1) + 1). So a layered construction over the base Q_a has density at most (s(a+1) + 1)/2^(a+1). Layering transports the density of a base dimension to all n; it cannot exceed it. ∎

Taylor's construction is Theorem 5 with a = 20, using I/O-paths with 2 roots and 5 tips.
- (J2) follows from three facts: Q_m-adjacent layers have opposite position parity, so an I-path meets only O-paths; the intersection rule V(I_r(t)) ∩ V(O_s(t')) = {r : r = s} ∪ {t : t = t'}; and colourings of root pairs (r_(x mod 2)) and tip pairs (a proper colouring of the conflict graph x ~ y ⇔ |x − y| ≤ λ(x+y), λ = largest power of 2 dividing).
- Its density 928503/2621440 is the mean path size over 2^20.

**Proposition 5.3 (tips are necessary).** The tip conflict graph X_m on {1, …, 2^(m−1) − 1}:
- equals Taylor's formula (checked for m ≤ 14);
- has clique number 3 (m ≤ 12);
- is 4-colourable for m ≤ 7 but not for m = 8 (complete backtracking);
- is nested in m, since the formula does not depend on m. Hence χ(X_m) ≥ 5 for all m ≥ 8, and with Taylor's Lemma 2, χ = 5.
In a scheme of Taylor's type, five tips are necessary and sufficient once m ≥ 8. The chromatic number exceeds the clique number, so the obstruction is not a clique.
Status: computer-assisted (`layering.py`). The 5-colourings were verified edge by edge for m ≤ 10.

### 5.4 Merge-loss calibration

H_n is 2^(n−4) disjoint 8-cycles covering 2^(n−1) vertices. A coil or snake with 2^(n−1) − l·2^(n−4) vertices has density 1/2 − l/16, so l is its loss per 8-cycle relative to H_n.

| Object | Density | l |
|---|---|---|
| Snevily's conjectured bound 3·2^(n−3) + 2 (as quoted) | 3/8 | 2 |
| Taylor (exact coefficient) | 928503/2621440 ≈ 0.354196 | 382217/163840 ≈ 2.3329 |
| Taylor (rounded) | 17/48 | 7/3 |
| Abbott–Katchalski | 77/256 | 51/16 |
| Coils Q5, Q6, Q7, Q8, Q9 (14, 26, 48, 96, 192) | 0.4375 … 0.375 | 1, 3/2, 2, 2, 2 |
| Snakes Q5..Q9 (14, 27, 51, 99, 192 vertices) | | 1, 5/4, 13/8, 29/16, 2 |
| Taylor coil / snake, n = 20 | 0.35437 / 0.35449 | 2.3300 / 149/64 |

Observations (exact arithmetic):
- The coil records in Q7–Q9 sit exactly at l = 2.
- s(6), s(7) and s(8) equal 3·2^(n−3) + 2 edges (26, 50, 98). The quoted Snevily expression would give s(9) ≤ 194 if it applied to snakes; which object the conjecture concerns has not been checked against the source.
- Beating 17/48 asymptotically means a single-component construction with average loss below 7/3 per 8-cycle of H_n. Measured against the S030 linear forest with 2^(n−3) four-vertex path components (density 1/2 − l'/8), it means a loss below l' = 7/6 per component.

## 6. Calibration tables

**n ≤ 9 (exact values and the record s(9) ≥ 191).** D_rec = N − (s + 1) is the deficit of an extremal or record snake. Σ_T M is from Corollary 1.1. Σ_T(r − 2) is from Corollary 1.2. "Cap" is the Hamming cap of Proposition 4.2.

| n | s(n) | vertices | N | D_rec | Σ_T M | Σ_T (r − 2) | Cap 2^n/(n+1) | 3·2^(n−3)+2 |
|---|---|---|---|---|---|---|---|---|
| 5 | 13 | 14 | 16 | 2 | −12 | 10 | 5.33 | 14 |
| 6 | 26 | 27 | 32 | 5 | −26 | 38 | 9.14 | 26 |
| 7 | 50 | 51 | 64 | 13 | −22 | 128 | 16.0 | 50 |
| 8 | 98 | 99 | 128 | 29 | 120 | 346 | 28.44 | 98 |
| 9 | ≥ 191 | 192 | 256 | 64 | 772 | 894 | 51.2 | 194 |

At n = 9 the frozen upper bound is 240 (S009/S025, Palomar). At s = 242 vertices, Corollary 1.1 gives Σ M = 172, as in S009.

**n = 10..20 (edges).**

| n | Huang N − 1 | BHS coil (n ≥ 13) | Lukito coil (n ≥ 11) | Taylor snake (density) | Taylor coil | Best possible from Thm 4: N − ⌈2^n/(n+1)⌉ − 1 |
|---|---|---|---|---|---|---|
| 10 | 511 | – | – | – | – | 417 |
| 11 | 1023 | – | 994 | – | – | 852 |
| 12 | 2047 | – | 1995 | – | – | 1731 |
| 13 | 4095 | 3982 | 4000 | 2938 (0.35876) | – | 3509 |
| 14 | 8191 | 7978 | 8017 | 5844 (0.35675) | 5750 | 7098 |
| 15 | 16383 | 15983 | 16062 | 11673 (0.35626) | 11566 | 14335 |
| 16 | 32767 | 32012 | 32172 | 23318 (0.35582) | 23206 | 28911 |
| 17 | 65535 | 64077 | 64425 | 46576 (0.35535) | 46470 | 58253 |
| 18 | 131071 | 128307 | 128991 | 92989 (0.35473) | 92850 | 117273 |
| 19 | 262143 | 256891 | 258231 | 185903 (0.35458) | 185778 | 235928 |
| 20 | 524287 | 514283 | 516903 | 371711 (0.35449) | 371586 | 474354 |

The BHS and Lukito columns are coil bounds, as quoted and floored. The last column is what Theorem 4 *would* give if a maximal code-like A always existed; it is not a theorem about s(n). Zémor's rational form exceeds N for all n ≤ 20 (BHS remark), so it is not tabulated. Lower bounds for n = 10–12 were not transcribed.

## 7. Failed routes and exact barriers

1. **Moment/profile LPs (Task 2).** These are component-blind and tight at H_n (Corollary 2.3). Missing ingredient: a quantitative component-length constraint (BHS C3/C5 type, S009 flag-A type).
2. **Huang-square augmentation (Task 3).** Capped at 2^n/(n+1) by packing (Proposition 4.2) and too weak from n = 8. Missing ingredient: certificates that use whole exterior components (Corollary 3.3, Lemma 3.6) rather than spaced singletons.
3. **Trace-level spectral inequalities with constant-scale local lemmas (Proposition 3.7).** Order N/n only. Missing ingredient: Θ(2^n) exterior components of type (b), or a second-moment mechanism (Zémor/BHS) lifted to constant order.
4. **Connectivity–size trade-off (Task 4).** Λ_n(2^(n−3)) = N (S030) and p(8) = 1. Bounded-length arguments need p(L) < 1 for some L; the first open case is L = 9. Only Δ ≤ 2 exact halves are non-rigid (Q5 [12c 2p 1p 1p]).
5. **Constructions (Task 5).** Layering cannot exceed the base density (Proposition 5.2), and Taylor's tip scheme cannot use fewer than five tips for m ≥ 8 (Proposition 5.3). Improving (L) needs a better base object in a fixed dimension, or a scheme with a lower merge loss than l = 7/3. No new construction was found by mathematics this session; none was searched for.
6. **Abandoned computation.** A complete enumeration of Q6 exact halves with Δ ≤ 2 (not only 2-regular) produced no output after more than 25 minutes and was stopped. It is not part of the evidence.

## 8. In-session corrections

See CORRECTIONS.md (S033 entries):
- the exact-half Δ ≤ 2 component-size hypothesis was refuted;
- the sub-LP optimum was first mis-derived;
- the heuristic colouring in `layering.py` was replaced by complete backtracking (the clique number is 3, not 5);
- a mislabelled table header was fixed;
- an unevaluated C7 claim was removed from `barrier.py`;
- (L) is now checked on all subsets.

## 9. Status and verification inventory

**Proved by hand:** Theorem 1, Corollaries 1.1–1.2, Theorem 2 (modulo the finite Q4 facts, which are checked), Corollaries 2.1–2.3, Proposition 2.5, Theorem 3, Corollaries 3.1–3.4, Theorem 3.5, Lemma 3.6, Theorem 4, Proposition 4.2, Theorem 5 and Proposition 5.2.
**Conditional:** Proposition 3.7 (on Zémor's lemma as quoted).
**Computer-assisted:** Proposition 5.3 (χ(X_8) = 5) and the rigidity data behind Conjecture 2.6.
**Conjecture:** 2.6.
**Not claimed new:** Theorem 3 (CS decomposition), the parity product (S030), and the identities of Theorem 1 at n = 9 (S009).

`research/verification/s033/run_all.sh` rebuilds every log in about 6 minutes; `logs/SHA256SUMS` holds the hashes. Scripts:
- `s033lib.py`, the shared library;
- `moments.py`, for T1;
- `exact_half.c`, the complete enumeration of exact halves of Q4–Q6;
- `spectral.py`, for T3 and C3.1–C3.4;
- `barrier.py`, for T2 and C2.2;
- `huang_general.py`, for T4;
- `layering.py`, for T5, P5.3 and §5.4.

Inputs: the S029 enumerator `../s029/lf_count.c`, unchanged.
Computation rules respected:
- only rule-defined objects (H_n, Q5 snakes placed in faces, Taylor-type index schemes) were checked;
- exhaustive checks were run only on Q3–Q6 or on bounded index sets;
- certificate arithmetic is exact;
- no snake or coil search, SAT/ILP or stochastic search was run.
