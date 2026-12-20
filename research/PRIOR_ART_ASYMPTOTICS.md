# Prior art: asymptotic bounds for snakes and coils in Q_n (S033 baseline, 19 December 2026)

Scope: what is known about s(n)/2^n and c(n)/2^n as n → ∞. It was compiled in S033 from two papers read in full on arXiv (Taylor 2026; Byrnes–Harley–Spinu 2026) and from the bibliographies and statements quoted there. **Formulas marked "as quoted" were taken from those secondary statements and have not been checked against the original papers.** Check them before any citation in a manuscript. No external data banks were downloaded; Taylor's path files were not fetched (owner approval needed).

## Conventions and conversions

- s(n): maximum number of **edges** of an induced path (snake) in Q_n. A snake with s(n) edges has s(n)+1 vertices. c(n): maximum length of an induced cycle (coil); its length equals both its edge count and its vertex count.
- Much of the coding-theory literature (Danzer–Klee, Douglas, Snevily, Zémor, Solov'eva, Lukito) calls an induced *cycle* a "snake" or a "snake-in-the-box code", and some papers count vertices. Each bound below is labelled with the object it was stated for. "Snake" in this repository always means an induced path.
- Transfers that are always valid:
  - c(n) ≤ s(n) + 2: deleting one vertex of a coil of length C leaves an induced path with C − 1 vertices.
  - So any upper bound for snakes gives one for coils (+2), and any coil construction gives a snake construction (−2 edges).
  - An upper bound for coils does **not** automatically give one for snakes. Coil-only proofs (BHS's, for example) use closedness. No general transfer lemma is recorded here.
- Densities: the repository's constant is lim s(n)/2^n (if it exists). Huang's theorem gives s(n) + 1 ≤ 2^(n−1) vertices for n ≥ 5, i.e. density ≤ 1/2.

## Upper bounds (leading constant 1/2 throughout)

| Bound | Formula (N = 2^(n−1)) | Range | Object | Method | Source status |
|---|---|---|---|---|---|
| Huang (2019) | induced subgraph on N+1 vertices has Δ ≥ √n; so s(n)+1 ≤ N | n ≥ 5 (Δ ≥ 3) | any induced subgraph with Δ ≤ 2 (snakes and coils) | signed adjacency A_n, A_n² = nI, Cauchy interlacing | standard; used throughout the repository (S031–S033) |
| Danzer–Klee (1967), Douglas (1969), Deimer (1985) | early bounds of the form N(1 − O(1/n)) and refinements | — | coils | counting | named in the literature lists; formulas not transcribed here |
| Solov'eva (1987) | c(n) ≤ N(1 − 2/(n² − n + 2)) | n ≥ 7 | coils | counting | as quoted (BHS) |
| Snevily (1994), Discrete Math. 133, 307–314, DOI 10.1016/0012-365X(94)90039-6 | N(1 − 1/(20n − 41)) | n ≥ 12 | coils ("snakes" in his terminology) | local counting | as quoted (BHS); Snevily also conjectured c(n) ≤ 3·2^(n−3) + 2 (as quoted, CRC Handbook) |
| Zémor (1997), Combinatorica 17(2), 287–298, DOI 10.1007/BF01200911 | N(1 − 1/(89√n) + O(1/n)); rational form 1 + N·6n/(6n + √n/(6√6) − 7) | asymptotic; the rational form is below N only for n ≳ 10585 (BHS remark) | coils | Lemma 3.2: every 7-edge segment of a coil of length ≥ 9 has a vertex with a heavy exterior neighbour (exterior degree ≥ n/4); averaging | as quoted (BHS); first bound with deficit ≫ N/n |
| Lukito (1998, thesis) | N(1 − 1/(4n − 9)) | n ≥ 11 | coils | counting | as quoted (BHS) |
| Lukito–van Zanten (2001) | N(1 − (2n − 20)/(5n² − 3n − 20)) + (16n − 80)/(5n² − 3n − 20) | as stated | coils | counting | as quoted (BHS) |
| Byrnes–Harley–Spinu (2026), arXiv 2610.36461 | c(n) ≤ N·8n(n−1)(5n−14)/(40n³ − 131n² + 4n + 136 − (5n−14)⌊3n/4⌋) | n ≥ 13 | coils | linear programme C1–C7 over exterior-degree classes, square occupancies, a connectivity constraint (C3), Zémor's lemma (C5) and heavy segments (C6a); dual certificate | read in S033 |
| Byrnes–Harley–Spinu, asymptotic | c(n) ≤ N(1 − 1/(30√(3n)) + O(1/n)) | n → ∞ | coils | same LP; parameter a ~ √(n/3) | read in S033 |
| This repository (S009, frozen; Palomar PALOMAR-2026-12-19-000064) | s(9) ≤ 240 | n = 9 only | snakes | exterior-profile LP with flags (r,e,q,t), moments, a connectivity-based flag-A cut; Lean-certified | registered |

**No upper bound with a leading constant below 1/2 is known** for snakes or coils, in any of the sources above. Question (U) of S033 is open.

## Lower bounds (constructions)

| Bound | Density s(n)/2^n | Range | Source status |
|---|---|---|---|
| Glagolev–Evdokimov (1970), Evdokimov (2014) | constant-density constructions | — | as quoted (Taylor); constants not transcribed |
| Abbott–Katchalski (1991), Utilitas Math. 40 | 77/256 ≈ 0.3008 | n large | as quoted (Taylor) |
| Taylor (2026), arXiv 2609.27483 | ⌈(928503/2621440)·2^n + 683/5⌉ ≥ (17/48)·2^n; 928503/2621440 ≈ 0.354196 | n ≥ 21; coils likewise | read in S033 |

Taylor's construction: 20 explicit paths in Q20, I_r(t) and O_r(t), with 2 roots and 5 tips. Layers of Q_n = Q20 × Q_(n−20) are visited in reflected Gray order: I-paths at even positions, O-paths at odd ones. Consecutive pairs share a root (r_(x mod 2)) or a tip (t_(c(x)), with c a 5-colouring of the conflict graph x ~ y ⇔ |x − y| ≤ λ(x+y), his Lemma 2). The density is the mean path size over 2^20, with no loss at the joins. Table 1 (snake edges): n = 13..20: 2938, 5844, 11673, 23318, 46576, 92989, 185903, 371711. Coils, n = 14..20: 5750, 11566, 23206, 46470, 92850, 185778, 371586. S033 Theorem 5 abstracts this scheme. S033 checked that five tips are necessary for it once m ≥ 8 (conflict graph not 4-colourable at m = 8; clique number 3).

## Comparison of the local-counting LPs (BHS versus S009)

| Feature | BHS (coils, all n ≥ 13) | S009 (snakes, n = 9) | Exact counterpart in S033 |
|---|---|---|---|
| Variables | y_m: exterior vertices with m coil neighbours; z: length | exterior flags (r, e, q, t, K) with multiplicities | profiles (σ, r, e, q, t, K) of Theorem 1 |
| Degree sum | C2: Σ m y_m = (n−2)z | Σ r and Σ e per parity | (G1), (G7) |
| Square count | C4: (n² − 3n + 3)z − Σ C(m,2) y_m ≤ C(n,2)N | Σ M = 3076 − 12s (n = 9) | (G5) with F0 ≥ 0; (G6) in general n: Σ M = (n² − 9n + 12)(N − s) + 4 |
| Connectivity | C3 (a closed sub-configuration would be the whole coil; uses the Abbott–Katchalski lower bound) | flag-A cut: an e = q = 0 (or q = 1) degree-2 exterior vertex forces a closed component, so ΣA ≤ 2 | Theorem 2: the eight-cycle half H_n satisfies every component-blind constraint |
| Long-range input | C5: Zémor's Lemma 3.2 (needs coil length ≥ 9); C6a: heavy segments | port saturation, joint face closure (Q9-specific) | none (open: S034) |
| Result | 1 − Θ(1/√n) | 240 at n = 9 | barrier: C1, C2, C4 alone allow z = N·2(n−1)/(2n−3) > N |

S033 conclusion (Theorem 2 and Corollary 2.3 of the S033 report): the component-blind part of both LPs is satisfied with equality by a 2-regular induced subgraph of size exactly 2^(n−1) (disjoint 8-cycles, every exterior vertex of S009 flag type A). The only constraints that separate a coil from H_n are BHS C3 and C5 and S009's flag-A cut, all of which use connectivity or component length. To get any constant below 1/2, a proof must therefore control component lengths quantitatively (S033 §2.4).

## Spectral prior art

- Huang (2019, sensitivity conjecture): the signed matrix A_n (A_1 = [[0,1],[1,0]], A_n = [[A_(n−1), I],[I, −A_(n−1)]]), A_n² = nI, interlacing.
- The CS-decomposition form of S033 Theorem 3 (spec(A_T) = −spec(A_S) ⊎ {±√n}^(2^(n−1)−|S|) when ‖A_S‖² < n) is a standard consequence of A/√n being a symmetric orthogonal involution (Davis–Kahan CS decomposition). It is **not claimed as new**; its use for snakes (deficit = multiplicity of √n in the exterior, gap corollary) was not found in the sources read.
- McKee–Smyth (2007), integer symmetric matrices of spectral radius at most 2 (cyclotomic signed graphs): the maximal connected ones are the toroidal tessellations T_(2k), the signed cycles C_(2k)^(++) and C_(2k)^(+−), S_14 and S_16 (the signed 4-cube). Quoted from memory, not re-read in S033. S033 Corollary 3.3 says that, for every n ≥ 5, every exterior component of an induced subgraph with Δ ≤ 2 is either cyclotomic in this sense or has λ_max = √n, and so contains a vertex of exterior degree ≥ √n. For n ≥ 17 the two cases are told apart by the maximum degree.

## Not read / to do

Wojciechowski's survey (math.wvu.edu/~jwojciec/research/05snakes.pdf), and the originals of Snevily 1994, Zémor 1997, Solov'eva 1987, Lukito 1998, Lukito–van Zanten 2001, Abbott–Katchalski 1991 and Evdokimov 2014. These are needed before any manuscript cites the quoted formulas. Also needed: the precise form of BHS C6 and C7, which were not transcribed in S033 (done in S034; see below).

## S034 additions (20 December 2026)

**BHS constraints, transcribed from arXiv 2610.36461 (HTML v1).** Variables: y_m = number of exterior vertices with exactly m coil neighbours (m = σ here), coil length z, N = 2^(n−1).
- C1: Σ_m y_m = 2N − z.
- C2: Σ_m m·y_m = (n−2)z.
- C3 (their Lemma 1, n ≥ 13): (n−1)y_(n−1) + 4y_(n−2) − y_(n−3) ≤ 2z.
- C4: qz − Σ_m C(m,2)y_m ≤ C(n,2)N, with q = n² − 3n + 3.
- C5 (Zémor's lemma, as paraphrased by BHS; coils of length ≥ 9): Σ_{m≤M} m·y_m ≥ z/8, with M = ⌊3n/4⌋.
- C6a (no C6b): Σ_m p_m y_m + 3a² Σ_{m≤M} y_m ≥ β_a(z − 10), with:
  - β_a = (a − 8)/3;
  - p_m = 7m − 8m²/n for m ≤ M;
  - p_m = 4m(n − m)/n for m > M.
- C7: y_m ≥ 0.
- Dual objective: 2Nλ₁ + C(n,2)Nλ₄ + 10β_aλ₆. Asymptotic parameter: a_n = √(R/(3n)), R = n² − 14n + 32, valid for n ≥ 206.
- The paper states no bound for induced paths. Its reference list was not read.

**This repository, S034** (general n; see research/S034_OPERATION_LONG_CYCLES.md):

| Source | Bound | Range | Object | Method | Status |
|---|---|---|---|---|---|
| S034 Corollary 4.7 | deficit ≥ (n−6)N/(22n³ − 351n + 258) (coils); ≥ (n−6)(N − 22n² + 22n − 11)/(22n³ − 351n + 258) (snakes) | n ≥ 7 (snakes nontrivial from n = 13) | coils and snakes | Huang signing, order-2 spectral weight, window lemma, meeting lemma (quadratic stability) | proved; for coils weaker than Solov'eva 1987 by a factor ≈ 44 |

- **Spectral hole constraint (new valid constraint for the BHS LP).** y_(n−1) + 2y_n ≤ 8(n−3)D/(n−6), with D = N − z; for snakes add 2. For n ≳ 400 it is weaker than C3 in BHS's regime. Its effect at moderate n is untested.
- **Zémor 1997.** The original was not read. Whether Lemma 3.2 holds for interior segments of induced paths is undecided.
- **Snevily's 3·2^(n−3) + 2.** The object is undetermined, because the original was not read. s(6..8) = 26, 50, 98 attain it exactly; c(6..8) = 26, 48, 96 attain it only at n = 6.
- **Searches.** Web searches found no prior classification of induced 2-regular half-size subgraphs, or of partitions of Q_n into two induced 2-regular classes, and no stability theorem of the S034 type. That is "not found", not "new"; the partition theorem in particular may be folklore.
