# U003 child A — Independent audit of S012 necessary conditions (2026-12-20)

## Verdict

**No invalid or unproved cut found. No mathematical blocker.**
Subject to the level statement below, the chain is complete:

> A 240-edge snake has a 241-vertex induced prefix; its complement profile
> counts form a nonnegative **integer** aggregate satisfying the S012 system
> (57,638 profiles, 91 equality rows, 220 inequality rows) in exactly one of
> the two endpoint cases `double=0` (D≥4) or `double=2` (D=2). U002's exact
> certificates exclude integer aggregates in both cases (fresh reruns below).
> Hence **s(9) ≤ 239 edges**.

**Level of proof — precise.** This is an *audited exact-certificate proof*:
(i) the aggregate-infeasibility step is machine-checked exact integer
arithmetic (certificates + independent verifiers, rerun fresh in this audit);
(ii) the geometric necessary conditions (profile filters, equality targets,
every cut family) are human derivations, rederived/red-teamed line by line in
this audit against repo sources S003–S012 — they are **not Lean-formalised**
and not externally peer-reviewed; (iii) the encoding of those conditions as
`coeff`/`eqcoef`/`profiles` code is human-audited against the derivations,
byte-identical to the repo original, with the two enumeration tables
(cap/leaf) independently reimplemented in JS and matched in full.
Remaining gaps are formalisation gaps only: no Lean kernel proof of the
geometry or of the encoding, no external acceptance. Those are blockers for
calling it a formal/machine-checked theorem, not gaps in the mathematical
argument as audited.

Notation: S = induced path, |S|=241 vertices (240 edges), endpoints same
parity, relabelled parity 0; T = complement (271 vertices). For x∈T:
p = parity, r = #T-neighbours, e = #endpoint neighbours, q = #three-S
squares at x, t = #all-T squares at x, K = sorted degrees (r-values) of
T-neighbours, n_k = multiplicity of k in K. B owners: u=(r,e,q,t)=(2,0,1,1),
z=(2,1,0,1), v=(2,2,0,1), B=u+z+v, b33=u·[K=(3,3)], A=(2,0,1,0),
pure=(3,0,0,0), src = (r=3,t=1,K=(1,3,7)) (identity forces e=q=0),
H_p = Σt over r≥7 parity p. Row (p,name) ≤ bound; bounds are 0 except
A≤2, leafmarks≤4, (0,closure)≤2, (1,zcomp3)≤2, (0,jointclosure)≤24,
(0,pureleaf)≤4 (exception allowances, each justified below).

## 1. Transcription check

- Repo `jfairfaxball-348/snake-in-a-box` at head `a0f9b142…`, read-only via
  `/opt/hatch/bin/github call-read-tool get_file_contents`. Fetched copies in
  `audit/repo/`.
- `research/verification/verify_s012.py` vs local `U002-code/verify_s012.py`:
  **byte-identical**, sha256
  `ae8864b7cf2ebcc4ae7a9b8b251716c8eb4c4cdba1638349295d9eab64efd21c` both.
  `s012_witnesses.json` likewise identical, sha256
  `b56ab74d7adc1f858ce48c9220b626e8b78896abe50c043077a59edbddf4d0eb`.
- `model.py` (discovery only, floats): BOUNDS dict and equality targets
  identical to `verify_s012.py:verify()`; rows built from the same
  `coeff`/`eqcoef`. No proof step trusts `model.py` floats: both exact
  verifiers rebuild profiles/coeff/eqcoef from `verify_s012.py` in integers.
- Independent JS (`verify_s012.js` + `verify_s011.js`, repo copies) rerun
  fresh in `audit/jscheck/`: both S012 witnesses pass all old+new cuts
  (support 46/40, denominators 488484/2237735, closure/leafhigh/partner/
  highshare/leafLow tight as in S012 §5); old S011 witnesses fail leafhigh
  etc. with the exact excesses quoted in S012. Python `verify_s012.py`
  rerun: both cases pass, max scaled excess 0.
- cap_table/leaf_table (r=4,5,6; 12/11/7 K-values): Python row-first tables
  **exactly equal** JS column-first tables, all entries (`js_tables.json`).
- Row inventory recomputed (`enumerate_rows.py/.out`): 57,638 profiles
  (p0: 20,442; p1: 37,196; by r: 14,137,659,1914,4306,8403,13935,12698,
  15572), 91 eq rows, 220 ub rows, 38 ub families (table §4). Max |eq
  coeff| 42, max |ub coeff| 72, max terms/column 54, max column abs-sum 457.

## 2. Equality rows and profile filters (all checked)

Equality targets, rederived: |T_p|=135+p; Σr=375 per parity (each T–T edge
contributes 1 to each parity; total T–T edges 375); Σe=16p (16 endpoint
marks, all parity 1); Σq=119+p (239 three-S squares, middle-vertex parity
split 119/120); ΣM=184 for M=(r−2)(r−3)−t (square-occupancy count:
ΣC(9−r,2)=4535+2F, Σt=4F, F cancels — S009 §1 formula at s=241);
t_0=t_1 (each all-T square has 2 corners per parity); directed degree
handshake ('edge',a,b): #{p0 edges a→b}=#{p1 edges b→a}, 80 rows ((1,1)
absent: no adjacent T leaves); double = #{e=2} = case value (§3).

Profile filters in `profiles()` — each is necessary, so no real T vertex is
excluded (overinclusion elsewhere is safe):
- r=1,K=(1) excluded; lo≤hi per port and Σlo≤2t≤Σhi, lo=max(0,r+k−10),
  hi=0 if k=1 else min(h−1,k−1), h=r−n_1 (common-T-direction count l on an
  edge: lo≤l≤hi, Σl=2t). t≤C(h,2) likewise.
- Local identity 2q=2(9−r)−e−r(10−r)+ΣK−2t (t derived from it): rederived
  via Σ over S-neighbours x+i of their S-degree = 2(9−r)−e = 2q + #{mixed
  direction pairs with S fourth corner}, plus ΣK counting. ✓
- q≤max(0,8−r): q-graph on 9−r S-directions is a forest (subdivision is a
  subgraph of the path). e≤min(2,9−r); e>0⇒p=1; A⇒p=0 (A's square opposite
  is an endpoint, same parity as A).
- Hashimoto star cut r+K_0+K_1+K_2≥12 (r≥3): imported Lemma 2.4
  (PRIOR_ART_HASHIMOTO.md), **proved independently here**: centre x, three
  T-neighbours in directions a,b,c; for each of the other 6 directions d the
  column {x+d, x+a+d, x+b+d, x+c+d} is not all-S (x+d would have 3 S
  neighbours), columns are disjoint, and Σr over centre+leaves
  = 6 + 2·#{pair-sums in T} + Σ_d #{T in column d} ≥ 6+6=12. ✓ No reliance
  on the external manuscript.
- r=2 traps: (e=q=0) excluded (closed S-component ≤28 vertices, S009 §1);
  (e>0,q=0,t=0) excluded (e=1: 3-edge complete path; e=2: opposite corner
  S forces 6-edge endpoint-to-endpoint path, T forces t=1 — S010 §2).
- Owner classification: u,v⇒K∈{(2,4),(3,3)}, z⇒K=(2,3), high opposite
  ≥7 (u,v) / =8 (z: degree-2 companion identity forces r(c) even, ≥8, ≤9);
  unique square ownership (S004/S009/S010 geometry, rechecked). Pure
  n_1≤1 (two leaf ports isolate a diagonal, S010 §3).

## 3. Case exhaustiveness (double=0 / double=2 only)

Endpoints distinct, same parity (240 steps), so endpoint distance D is even
and ≥2: D=2 or D≥4. e=2 sites are exactly common T-neighbours of the
endpoints. D=2: exactly 2 common neighbours in Q9, both in T (a common
S-neighbour would make the whole path 3 vertices). D≥4: no common neighbour
at all. Hence double=2 iff D=2, double=0 iff D≥4 — exhaustive, no other
case. Prefix reduction: any snake with ≥240 edges has a 241-vertex induced
prefix, to which the above applies. ∎ (for the reduction to the two systems)

## 4. Cut families — statement, source, verdict

Verdict key: **Checked** = derivation rederived/red-teamed in this audit and
encoding in `coeff` matches it (parity of demand/capacity rows verified per
family — the S012 discovery bug was a missing r≥7 guard in `hh`; the
verifier code has the guard, confirmed). Sources: repo session docs in
`audit/repo/`.

| Family (rows) | Statement (≤ bound) | Source | Verdict / gaps |
|---|---|---|---|
| A (1) | #A ≤ 2 | S009 §1 | Checked: A opposite an endpoint; path steps c,c+i,lateral,i recover owner ⇒ ≤1 per endpoint. |
| leafmarks (1) | Σ_{r=1} e ≤ 4 | S010 §4, S011 §1 | Checked: regular/exceptional leaves per endpoint; ≥3 regular at one endpoint impossible (pair vertex = other endpoint); 2 regular ⇒ D=2, both common, no exceptional/other regular; else ≤2 incidences/endpoint. |
| closure (2) | pure_p − Σ_{1−p} cap ≤ 2 (p=0), 0 (p=1); cap = min(old iso cap, cap_table if r∈4..6,e=q=t=0) | S009 §3, S010 §3, S012 §4 | Checked: pure opposite y, 3≤r(y)≤6, isolated triple, ≤2 triples/four-set (endpoint-lateral excluded by e(x)=0), cap(m)=0,0,0,1,2,5; r(y)=3 exceptions ≤2, parity 0 only. cap_table enumeration logic checked (row-sum-2 matrices, K from column sums, double-hit ≤2, distinct pairs, no triple hit) + JS match. |
| pureleaf (2) | Σ pure·(1+[n_1=1]) − Σ_{1−p} leafcap ≤ 4 (p=0), 0; leafcap=min(2·cap, leaf_table) refined, else 2·cap_old | S012 §4 | Checked: leaf triple ⇒ every double-hit pair contains leaf direction, opposite pair unique in family (leaf's unique T-neighbour); weighted enumeration overincludes leaf choices ⇒ upper bound; exceptions ≤2 sources × demand ≤2 = 4, p=0. JS table match. |
| jointclosure (2) | 6·pure_p+3·linked_p −3Σ_{1−p}J −Σ_{1−p,r1,K3}(q+e) ≤ 24 (p=0), 0; linked=(3,0,0,1,n_1=1), J=2cap (r4), C(iso,2) (r5–7) | S011 §5, S012 §2,§4 | Checked: linked source T-branch (isolated pair at y, pair∉pure triple, pairs distinct ⇒ pairs+2·triples≤C(m,2), m≤4) or S-branch (consumes ≥3−h of q(leaf), q+e≥3 unless exceptional); allowance 6·2 (pure exc.) + 3·4 (linked exc., h>0 ⇒ marked leaf, ≤4) = 24, p=0 only. |
| 128 (2) | leaf128_p + pure126_p ≤ #{marked r1,K=(3)} opposite | S012 §2 | Checked: K128 t=1 and pure K126 force marked leaf; injection by leaf (unique T-neighbour). |
| leafhigh (2) | R_{1−p} ≤ 2(H_p−B_p), R=#src | S012 §3(1) | Checked: src square at degree-7 neighbour c is unowned (no B owner corner possible), ≤2 src ports per unowned high square, distinct ports. |
| highshare (2) | R_{1−p} ≤ H_p−B_p + Σ_{p,r3} min(t,C(n_3,2)) | S012 §3(2) | Checked: shared square's opposite corner is degree-3, square uses two degree-3 ports there; injection into such square incidences. Parity of capacity row verified. |
| partner (2) | R_p ≤ Σ_{1−p,r3,non-src} min(n_3,2t) + Σ_{1−p,r7} min(t,n_3n_7) | S012 §3(3) | Checked: charge degree-3 square neighbour edge (distinct edges, ≤min(n_3,2t) per site); if partner also src, charge square at degree-7 neighbour (≤min(t,n_3n_7)), injective. |
| jointport (2) | 4b33_p+z_p+2v33_p+2R_{1−p} ≤ 2Σ_{p,high} n_3 | S012 §3(4) | Checked: per degree-3 port of high c, demand ≤2 (unmarked owner monopolises by separation; marked owners ≤2 per port; src port cannot be B companion — src has no degree-2 neighbour; v24/u24 demand safely omitted). |
| g1,g2,g3,g4 (8) | S009 owner port capacities at high opposite: b33≤min(t,⌊n_3/2⌋); z≤min(t,n_2,2n_3) at r=8; 2u+z≤min(2t,n_2+n_3+n_4); 4b33+z≤2n_3 (sums per parity) | S009 §2 | Checked: unmarked owner edges port-disjoint from all owner edges (separation proof rechecked); marked sharing limits. g2 capacity only r=8 is correct: z opposite degree exactly 8. |
| g2all,g3all,g4all (6) | v-inclusive variants: z+v≤min(t,n_2+n_3+n_4); 12u+9z+(6 or 8)v≤6min(2t,n_2+n_3+n_4); 4b33+z+2v33≤2n_3 | S010 §2 (sketch) | Checked by rederivation (doc sketch thin): marked owner edges form graph on low ports, cycle components are all-v33 with port graph-degree ≤2 ⇒ edges≤ports; g3all by port charging (deg2 port 6, deg3 port 3+3, deg4 port 2+2+2; u monopolises 2 ports). No gap in statement. |
| k2,k3,k4 (6) | B·n_2≤Σ_high n_2; (2u+z+v)n_3≤2Σ_high n_3; (3u+v)n_4≤3Σ_high n_4 | S010 §2 | Checked: per companion-degree port capacity (deg2 monopolised, deg3 ≤2 owners, deg4 ≤3, unmarked monopolises with full weight). k3 demand equals g4all demand; harmless duplication. |
| Btot (2) | B_p ≤ H_p | S008–S010 | Checked: each B square counted once in t at its high opposite (same parity as owner), distinct squares. |
| U (1) | 4B−Σt ≤ 0, i.e. B≤F | S004–S011 | Checked: B owned squares ⊆ F all-T squares, Σt=4F. |
| hi (2) | 2B_p+4B_{1−p}+2H_p−Σt ≤ 0 | S008/S011 (implicit) | Checked by rederivation: equivalent to unowned high incidences at parity p ≤2 per unowned square. |
| hh (2) | B_p + Σ_{high p}(max(0,max L,⌈ΣL/2⌉)−t) ≤ 0, L=lo over high ports | S008, S009 §1 | Checked: squares on a high–high edge are unowned; term ≤ unowned squares at c. **r≥7 guard present in verifier** (the discarded S012 discovery cut lacked it; not present here). |
| I (128) | Σ_{p,r=a} L(a,b) ≤ Σ_{1−p,r=b} V(b,a), a,b∈2..9 | S009 §4 | Checked: both sides bound Σ l(edge) over a–b edges; L,V formulas rederived term by term. |
| Aport (8) | Σ_A n_k ≤ Σ_{p1,r=k,n_2>0,non-B} e, k=1..8 | S010 §2 | Checked: A companions marked by opposite endpoint, charge per endpoint incidence ≤e(y); companion not B (B square would give A a degree-≥8 neighbour, contra ΣK=4); n_2>0 automatic. k=9 row absent because A has ΣK=4. |
| ucomp3 (2) | 2b33_p ≤ Σ_{1−p} cap3, cap3=min(t,n_2,n_high) at r3,t≤2,n_1=0 | S010 §5 | Checked: companion charges at y ≤ each of t (distinct squares), n_2 (distinct owner ports), n_high (separation: distinct high opposites); companion automatically t≤2,n_1=0 (identity). |
| ucomp4 (2) | Σ u·n_4 ≤ Σ_{1−p} min(t−1,n_2,n_high) at r4,2≤t≤4,n_1=0 | S010 §5 | Checked: extra–extra square at companion is uncharged (neither extra port degree 2, else t(extra)=0 contra square), so charges ≤t−1; n_2/n_high as ucomp3. |
| extra2 (2) | 2b33_p − Σ_{p,r2,t0} n_3 ≤ Σ_{1−p} other, other=cap3 with cheap K22H zeroed | S010 §5 | Checked: cheap companion incidence redirected to its extra degree-2,t0 site, distinct charged edges, capacity n_3 there. |
| lateral / lateral_all / cheap_t0 (6) | S011 L1/L2/L3: 4b33−3O≤2W; 2C+4b33−4O−N≤4W; 2C−N≤2L (O=other sum, W=#{r2,t0,n_3>0}, N=#{r2,t1,n_3>0,non-B}, C=#{cheap,t1}, L=Σ_{r2,t0}n_3) | S011 §2–3, rechecked S012 §1 | Checked: double-cheap exclusivity geometry (both missing laterals, forced T vertices, no mark exception) and the three counting arguments, incl. low–low K22H sites not double-counted (would force B profile). Encoding matches L1–L3 exactly. |
| zextra (1) | z ≤ Σ_{marked, odd r} n_3 (parity 1) | S010 §5 | Checked: z's degree-3 companion extra neighbour is marked, odd degree; charged edge unique, capacity n_3 at extra site. |
| zcomp2 (2) | z ≤ #{r2,t1,n_2>0,K_max=8} opposite | S010 §5 | Checked: degree-2 companion site determined by owner. |
| zcomp3 (2) | z − Σ_{1−p} min(t,n_2n_8) at r3,t≤2,n_1=0 ≤ 2 (p=1 row) | S010 §5 | Checked: companion charges ≤cap except extra-degree-1 (K128, n_1>0) companions, ≤2 such (exceptional marked leaves) — the bound 2 is exactly that allowance, not an unexplained slack. |
| zmatch (16) | For each subset J⊆{1,3,5,7}: z ≤ Σ_{marked deg k∈J} n_3 + #{companion K28k, k∉J} | S010 §5 | Checked: extra degree k odd (identity), k=1⇒e=2 encoded; charge either to marked extra site or companion site per subset choice. |
| c2,c3,c4 (6) | Σ B·n_k ≤ companion capacity opposite: k=2: #{r2,t1,n_2>0,K_max≥7}; k=3,4: Σ_{r=k,t≤2(k−2)} min(t,n_2·n_high) | S009 G5, S010 §5 | Checked: B companion incidences charge distinct (degree-2,high) squares at companion site, ≤min(t, #port pairs); companion t≤2 (k=3) / t≤4 (k=4) proved (owner+extra pair never all-T), so capacity-zero sites are never charged. |

No family relies on solver output, floating point, or the discarded S012
discovery cuts. Weakening/omissions found are all in the safe direction
(demand omitted: v24/u24 in jointport/g4all, v in g3/g4; allowance bounds
above; overinclusive profiles).

## 5. Exact certificate verifiers — fresh reruns

Sequential, `nice -n 10`, memory-light (child maxrss 255MB / 206MB):

- `U002-code/exactify/verify_all.py` (double=0): **ALL CHECKS PASS** (11.6s).
  r6 bound 0.673360<1, r≥8 bound 0.774140<1, alive 20,965; 218 sequential
  subset certs eliminate 16,852 cols, worst bound 0.999716<1, alive 4,113;
  Farkas obj/Q=−14.311300<0, min lhs 0. Log: `audit/rerun_verify_all.log`.
- `U002-code/d2cert/verify_package_d2.py cert_package_d2.json` (double=2):
  **EXACT CERTIFICATE VALID** (42.7s wall under load). 3+58 certs, alive
  20,965→309; Farkas obj_num=−199,610,661, Q=10^6, min lhs 0.
  Log: `audit/rerun_verify_package_d2.log`.

Verifier logic audited: certificate = integers Y (eq), Z≥0 (ub), Q>0,
lhs=EmᵀY+UmᵀZ, obj=beᵀY+buᵀZ; for integer x≥0 with Em x=be, Um x≤bu,
lhs·x≤obj; lhs≥Q on a class and ≥0 on remaining alive with obj<Q forces
class mass <1, hence 0; final Farkas lhs≥0 on alive, obj<0 is a
contradiction. Sequential alive maintenance (exactify) and
simultaneous-on-post-batch0 checking (d2cert, stronger) both sound.
Row-order integrity: exactify asserts cert ek/uk equals rebuilt order for
the r-class certs and checks all other certs directly in rebuilt order
(passing check is order-independent proof); d2cert parses package ek/uk
(91/220) and indexes every coeff/eqcoef key through them (a missing/extra
row would KeyError / fail length). Overflow: int64 matvec with asserted
bounds — col_abs_max=457, max|Y,Z|≈2.0×10^9 (exactify) / 3.16×10^9
(d2cert, bound 54·72·max|Y,Z| with max terms/column exactly 54, max
|coeff| 72): worst-case |lhs| ≤1.5×10^12 ≪ 2^62. Objectives in Python
big ints, asserted equal to certificate obj_num. No solver trust anywhere.

Corroboration (not proof): 196 random greedy induced paths in Q9
(43–111 vertices, endpoint distances 2/4/6/8, `random_snake_test.py`):
every complement profile lies in `profiles()` and no ub row violates its
bound on any path.

## 6. Blockers / residual gaps

Mathematical: **none found** — every cut family, profile filter, equality
target and the case split checked above; transcription byte-identical;
both exact verifiers rerun and pass.

Formalisation (explicit, for the notify decision): the geometry and the
`coeff` encoding are human-audited, not Lean-checked; no external peer
review. If "proved properly" requires machine-checked geometry, that work
remains (formalise S009–S012 derivations + encoding in Lean, or an
independent second human audit). As a mathematical proof with exact
certificates, it is complete at the level stated in the Verdict.

Artefacts: this file; `audit/repo/` (fetched S003–S012, verifiers,
registers), `audit/enumerate_rows.py/.out`, `audit/jscheck/`,
`audit/js_tables.json`, `audit/random_snake_test.py`,
`audit/rerun_verify_all.log`, `audit/rerun_verify_package_d2.log`.
No repo writes made.
