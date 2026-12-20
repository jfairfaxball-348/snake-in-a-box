# S031 — Operation Integrality Audit (20 December 2026)

**Outcome: s(9) <= 239 edges.** No induced path in Q9 has 240 edges (241 vertices). The proof imposes integrality on the S012 profile-count relaxation and closes both endpoint cases with 283 exact integer certificates. The integrality argument and the certificate package were produced by Meta's Muse agent at the owner's direction. This session checked them independently:
- all 283 certificates pass an independent pure-integer checker built from this repository's `verify_s012.py`;
- every geometric inequality the certificates use was re-derived by hand, or (for two families) shown to be unnecessary;
- one written justification (`ucomp4`) was wrong and is repaired here;
- no error was found.

**Level.** This is an audited, computer-assisted proof. It is **not** formalised in Lean and has had no independent human review. The Lean/Palomar-certified bound is still S009's 240 (`Snake240.snake_9_upper`), which is unchanged; `formal/`, the metadata and the Palomar package are untouched. Bounds: **191 <= s(9) <= 239** (239 audited; 240 kernel-certified).

Branch `claude/busy-curie-pxoo4e`, from `main` at `ab3d40b`. No snake or coil search, no SAT/ILP. The LPs are over the S012 profile aggregate only, as in S010–S012. No Lean work, at the owner's instruction.

## 1. Provenance and scope

The owner supplied two documents:
1. Muse's note claiming s(9) <= 239, for review. The owner asked for a report only: no Lean, no write-up.
2. After the first review asked for the certificates, the package `Snake239_certificate_package_1.zip`, vendored unchanged in `research/verification/s031/muse_package/`.

Muse's `MANIFEST.sha256` verifies. Its `verify_s012.py` is byte-identical to `research/verification/verify_s012.py` (SHA-256 `ae8864b7…d21c`). The owner then asked for the repository to be updated fully and the result not hidden.

The S012 system has:
- 57,638 parity-specific profiles (p, r, e, q, t, K);
- 91 equality rows (90 nonzero; the parity-0 endpoint-mark row is identically zero);
- 220 inequality rows in 38 families;
- six nonzero allowances: A <= 2, leafmarks <= 4, (0,closure) <= 2, (1,zcomp3) <= 2, (0,jointclosure) <= 24, (0,pureleaf) <= 4.

Its linear relaxation is feasible in both cases (S012 witnesses; reproduced). That is why S010–S012 could not prove <= 239.

## 2. The argument

**Case split.** A 240-edge snake has 241 vertices and same-parity endpoints (relabelled parity 0) at even distance D. The doubly marked exterior vertices are exactly the common neighbours of the endpoints:
- if D = 2 there are two, both exterior (a common S-neighbour would make the path 3 vertices), so `double = 2`;
- if D >= 4 there are none, so `double = 0`.

**Integrality.** The aggregate x counts exterior vertices by profile, so x is a nonnegative integer vector. Take integers Y (equality rows), integers Z >= 0 (inequality rows) and Q > 0, and set lhs = YᵀA_eq + ZᵀA_ub and obj = Yᵀb_eq + Zᵀb_ub. Then lhs·x <= obj.
- If lhs >= Q on a class C, lhs >= 0 on every profile still alive, and obj < Q, then mass(C) < 1. Since x is integral, mass(C) = 0 and the class is deleted.
- A final certificate with lhs >= 0 on the survivors and obj < 0 is a contradiction.

**Chains.**

| Case | Step 1 | Subset-mass certificates | Final contradiction |
|---|---|---|---|
| D >= 4 | r = 6 and r >= 8 classes deleted (bounds 0.673360, 0.774140): 57,638 → 20,965 profiles | 218 sequential, each a whole (p,r,e,q,t) class (tightest 0.999716): → 4,113 | obj/Q = −14.3113 |
| D = 2 | r = 6, 8, 9 deleted (0.538027, 0.659301, 0.856220) | 58 feature classes, all checked on the post-step-1 alive set (largest 0.974654): → 309 | obj/Q = −199.6107 |

## 3. Certificate verification

`indep_verify.py` (log `logs/indep_verify.log`) checks the package independently of Muse's code:
- it rebuilds the system from the repository's `verify_s012.py` and uses pure Python integers only (no numpy);
- it reads the package purely as JSON data;
- it requires every certificate's row labels to be a bijection onto the rebuilt rows;
- it recomputes every class from the profile tuples;
- it maintains the alive sets itself.

**Result: all 283 certificates are valid, and the chains reproduce exactly.** 238 of 311 rows carry nonzero weight (88/91 equality, 150/220 inequality), matching Muse's `ROW-WEIGHTS.md`.

Muse's two verifiers were read before use; their logic is sound. One gap: `verify_package_d2.py` does not check that the package's row labels are distinct. A duplicated equality label with a nonzero target could fake a contradiction. The independent checker closes this gap, and the package has no duplicates.

Step 1 was also re-proved from scratch (`exact_step1.py`, log `logs/exact_step1.log`), with HiGHS duals rounded to integers and verified exactly over all 57,638 profiles:
- D >= 4: r = 6 mass <= 0.620450 and r >= 8 mass <= 0.673036;
- D = 2: r = 6 <= 0.542684, r = 8 <= 0.663330, r = 9 <= 0.861694.

The LP maxima (`logs/lp_mass.log`) lie below Muse's bounds in every case, as valid certificates for the same system require.

## 4. Geometry: what the certificates use, and its status

Every load-bearing family was re-derived in this session for the same-parity, 241-vertex setting. Where S009's Lean proof covers an ingredient, it does so only in the opposite-parity, 242-vertex setting, so none of it is reused unchecked.

| Family (weighted rows) | Status in S031 |
|---|---|
| A <= 2 | Re-derived. The opposite corner y = x+a+b of an A-site is an endpoint: y has no generic S-neighbour (4-cycle), and two S-neighbours y+i0, y+j0 would close an 8-cycle. The path from y runs y, y+i0, (forced lateral), x+i0, so x = endpoint + second + third transition: at most one per endpoint. The allowance is exact. |
| leafmarks <= 4 | Re-derived. A marked leaf u+i is exceptional (u+i+a = v_2, at most one per endpoint) or regular. Two regular leaves force u+i+j to be the other endpoint (all its other neighbours have three S-neighbours), so D = 2. With D = 2 and two regular leaves, no exceptional leaf exists at u (it would force two different third transitions), and w's first step is also a. Total incidences <= 4 in both cases. Exact. |
| closure (2 on parity 0, 0 on parity 1), cap, cap_table | Re-derived. For a pure source the opposite y is T, I is a triple of isolated S-directions at y, and the diagonals need 6 − h hits (h = endpoint diagonals) in columns of at most two. Double columns form a forest on the diagonals, and a double path joining both endpoints is a complete short path. Hence r(y) >= 3, and r(y) = 3 only with an endpoint diagonal on a double path; that endpoint's second and third transitions recover x, so there are at most two exceptions, both of parity 0. At most two source triples lie in any four-set (the fourth-direction base vertex x+j is internal since e(x) = 0, with exactly one T lateral). `cap_table` was re-enumerated independently (`captable_indep.py`): identical for r = 4, 5, 6. |
| 128 | Re-derived. K128 (t = 1) forces a+b to be an endpoint (no hit is possible at a degree-2 b, and the T branch would isolate a+b). Pure K126 has at most one hit at a+b, so again an endpoint. Both inject into marked leaves with K = (3) by the leaf's unique T-neighbour. |
| partner, highshare, leafhigh, jointport | Re-derived. src = (3,·,·,1,K137) forces e = q = 0 by the local identity. Its square at the degree-7 neighbour is unowned. A shared square has a degree-3 opposite using two degree-3 ports. A src port is never a B companion (no degree-2 neighbour). |
| k2, k4, c2, c3, ucomp3, g1, g2, hh | Re-derived. Owner separation (S009 §2) holds in the same-parity setting: if x is unmarked, the shared base vertex v is internal; a marked partner, with q = 0, leaves v with one S-neighbour; an unmarked partner gives w three S-neighbours. Companion capacities follow. The degree-2 companion of z has K = (2,8) by the local identity. |
| ucomp4 | **Justification repaired** (§5). The row is valid. |
| I (93 interval rows) | Re-derived. L and V bound the same edge-sum Σ l from the two ends. Encoding and parities checked. |
| Aport | Re-derived. An A-site's companions are marked by the endpoint y, and are not B (t(A) = 0). The charge (A, companion) → (companion, y) is injective because each endpoint has at most one A. |
| zmatch (16), zextra, zcomp2, zcomp3 | Re-derived. z = (2,1,0,1) has K = (2,3) and a high opposite of exactly 8 (local identity at the degree-2 companion). The degree-3 companion has K = (2,8,k) with k odd, and its extra vertex is marked. k = 1 forces e = 2 (local identity at a leaf), so at most 2 such cases, which is the (1,zcomp3) allowance. |
| lateral, lateral_all (S011 L1, L2) | Re-derived, including the double-cheap exclusivity lemma: d = c+i+j is T (8-cycle), and A' cannot be a cheap high-square site through w (a degree-2 d has no square; a degree-2 z would get three T-neighbours). The L1/L2 counting checks. **Needed by the given chain**: deleting these two families makes 22 of its steps fail (§6). Whether some other chain closes without them was not tested. |
| g3, g3all | Not re-derived. **Not needed**: with both families deleted, every class LP maximum along the given chain stays below 1 (0.942 for D >= 4, 0.975 for D = 2) and both final LPs are infeasible (`logs/drop_g3.log`; float LP, evidence rather than proof). |
| Btot, U, c4, cheap_t0, extra2, g2all, g4, g4all, hi, jointclosure, k3, pureleaf | Carry no weight in any certificate. |

**Equality rows.** The general-s formulas (|T_p|, Σr, Σe, Σq, ΣM = 3076 − 12s, t balance, edge balance) were checked to hold exactly on all 28,944 real snakes of §6. At s = 241 they give the S012 targets.

**Profile filters.** All re-derived:
- no K = (1) leaf pair;
- port bounds lo <= l <= hi with Σlo <= 2t <= Σhi;
- the local identity;
- the q-forest bound q <= max(0, 8 − r);
- e <= 2, and e > 0 only on parity 1;
- the r = 2 traps (e = q = 0 gives a closed component; e = 1, q = t = 0 gives a 3-edge complete path; e = 2, q = t = 0 gives a 6-edge endpoint-to-endpoint path);
- the owner classes: u and v have K ∈ {(2,4),(3,3)}, z has K = (2,3), and A appears only on parity 0;
- pure sites have n1 <= 1 (two leaves isolate the diagonal);
- the Hashimoto star cut r + K0 + K1 + K2 >= 12 (the four-vertex column argument).

## 5. Correction: the `ucomp4` row

Row (p,ucomp4): Σ_{u owners, parity p} n4 <= Σ_{parity 1−p, r = 4, 2 <= t <= 4, n1 = 0} min(t − 1, n2, n_high).

S010 §5 asserts the t − 1 without proof. Muse's AUDIT.md justifies it by "neither extra port degree 2, else t(extra) = 0 contra square". That is false: a degree-2 extra w1 = a+i has the all-T square {w1, a, a+i+j, a+j}, so t(w1) = 1. The row is nevertheless valid.

**Setup.** Unmarked owner x = 0 with K = (2,4), T-directions a, b, high opposite c = a+b, and q-pair i, j. The degree-4 companion is y = a, with missing laterals w1 = a+i and w2 = a+j (so b+i and b+j are S); a+i+j is T because i+j is saturated. The T-ports of y are x, c, w1, w2:
- (x, c) is x's owner square;
- (x, w1) and (x, w2) are not squares (fourth corners i, j are S);
- (w1, w2) is always a square;
- (c, w1) is a square iff c+i ∈ T, and (c, w2) iff c+j ∈ T.

So 2 <= t(y) <= 4.

**Which other owners can use y.** Another unmarked owner using y has degree 2 and is w1 or w2.
- Its square cannot be (w1, c): that would give two owner edges sharing port y at c, which S009 separation forbids.
- So it is (w1, w2), with w2 high and K(w1) = (4, r(a+i+j)). That forces r(a+i+j) = 2, hence c+i+j ∈ S; deg(w1) = 2 forces c+i ∈ S.
- If c+j were S, then c+i+j, c+j, b+j, j, i+j, i, b+i, c+i would be an 8-cycle in S. So c+j ∈ T, and (c, w2) is an extra all-T square: t(y) = 3.
- w1 and w2 cannot both be owners: each would need the other to be high.

**Conclusion.** The number of unmarked owners at y is 1 <= t − 1, or 2 = t − 1 with n2 = 2 (x, w1) and n_high >= 2 (c, w2). Distinctness of the high ports and of the n2 ports is as for ucomp3. ∎

## 6. Evidence and sensitivity

**Real snakes** (`realsnake.py`, `logs/realsnake.log`). The test set is every odd-vertex sub-path of 161–191 vertices of the 191-edge record snake, the 192-coil minus each odd window (w = 1 gives D = 2), and the 100 Beam-Anchor 190-edge snakes. That is 28,944 genuine same-parity snakes, covering both endpoint cases. No profile falls outside the list and no inequality row is violated.
- **Limitation:** these complements have average exterior degree about 4.8, against 2.8 at 241 vertices.
- Of the low-degree structures, they contain B owners only (no A-sites, pure sites, marked leaves or src sites).
- 72 of the 220 rows never have a positive demand side, and 50 of those carry certificate weight. The derivations in §4 are the only support for those rows.

**Allowance sensitivity** (`logs/realsnake.log`). In the given certificates, raising A <= 2, leafmarks <= 4, (0,closure) <= 2 or (1,closure) <= 0 by 0.0001–0.004 breaks certificate seq95, whose bound is 0.999716. These allowances must be, and are, exactly right (§4).

**Row deletion** (`drop_test.py`; float LP replay of the given elimination order):

| Deleted families | Result |
|---|---|
| lateral, lateral_all | 22 steps fail (9 for D >= 4, 13 for D = 2); worst class maximum 1.486. The replay still deletes a failed class, so its later lines (D >= 4 LP infeasible from step 215) certify nothing. |
| g3, g3all | every step still closes |

A small weight in the certificates therefore does not mean a row is dispensable. Muse's weight table reads as if it did. Whether a different chain could avoid `lateral` is open; the replay tests only the given order.

## 7. What is not done

- **Lean formalisation.** Not started, at the owner's instruction. S009's Lean proof covers only opposite-parity ingredients.
- **Independent human review** of §4–5.
- **A minimal certificate.** Fewer families and fewer than 283 steps would shrink the formal obligation.
- **Prior art.** Leaps in Bounds (clone at `1e83f5e`, 19 December 2026) lists 240, this project's result, as the best upper bound; no 239 or lower is listed.
- **238.** Not attempted. It needs the opposite-parity, 240-vertex system. Muse reports that the 238 linear system is feasible; this was not checked here.

## 8. Reproduction

Inside `research/verification/s031/`, run `bash fetch_inputs.sh` and then `bash run_all.sh`; it takes about 20 minutes on one core. `fetch_inputs.sh` fetches the same pinned public witnesses as S027 (by git blob SHA; not vendored). `run_all.sh`:
- checks Muse's manifest and the identity of the system file;
- runs the independent certificate check, the cap-table re-enumeration, the step-1 LPs and exact certificates, the real-snake tests and the three row-deletion replays;
- writes `logs/SHA256SUMS`.

Muse's own verifiers are in `muse_package/` and are not needed for the independent check.
