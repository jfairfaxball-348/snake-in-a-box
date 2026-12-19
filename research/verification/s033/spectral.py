"""S033 Theorem 3 (spectral complement theorem and complementary degree inequalities): checks.

A = Huang-signed adjacency of Q_n (A^2 = nI). For S subset of V(Q_n), T = complement, A_S, A_T the principal blocks.
 (a) A^2 = nI for n <= 8 (exact).
 (b) Theorem 3(i): if ||A_S||^2 < n then spec(A_T^2) = spec(A_S^2) plus the eigenvalue n with multiplicity |T|-|S|;
     exact part: rank(A_T^2 - nI) = |S| (fraction-free elimination);  numerical part: the eigenvalues of A_T are
     -spec(A_S) together with +sqrt(n) and -sqrt(n), each with multiplicity 2^(n-1)-|S|.
 (c) Theorem 3(iii) (CDI, orders 1 and 2): for c >= ||A_S||^2 (c <= n),
        sum_T (c - deg_T)_+            <= sum_S (c - deg_S)
        sum_T (c^2 - deg_T^2 - gam_T)_+ <= sum_S (c^2 - deg_S^2 - gam_S)
     with (A_T^2)_xx = deg_T(x) and (A_T^4)_xx = deg_T(x)^2 + gam_T(x) checked exactly (gam = open pairs).
 (d) Corollary 3.2: at |S| = 2^(n-1), Delta(T) <= ||A_S||^2.
 (e) Theorem 3(ii) per component and the gap corollary: for Delta(S) <= 2, n >= 5, every component C of T has
     spec(A_C) in [-2, 2] u {-sqrt(n), +sqrt(n)}, the deficit 2^(n-1) - |S| equals the sum over components of the
     multiplicity of +sqrt(n), and every component with a vertex of T-degree >= 5 has lambda_max = sqrt(n) (hence
     maximum T-degree >= sqrt(n)).  Checked on every 14-vertex Q5 snake (in Q5) and on every 64th one placed in
     the face x_6 = ... = 0 of Q7 and Q8 (floating point, tolerance 1e-7).
 (f) Corollary 3.4 (4-cycle rigidity): if S is 2-regular, |S| = 2^(n-1), and every component of S is a 4-cycle, then
     T is 2-regular and every component of T is a 4-cycle.  Checked on all exact-half 2-regular sets of Q5 and Q6
     (lists from exact_half.c), together with the observed rigidity data (component types of S and T, ||A_S||^2).
Inputs: every subset of Q4 (65,536), every 14-vertex snake of Q5 (15,360), every exact-half Delta<=2 set of Q5 and
every exact-half 2-regular set of Q6 (lists from exact_half.c).  The norm ||A_S|| is computed in floating point; only
the classification "||A_S||^2 < n" and the integer c = ceil(||A_S||^2 - 1e-9) depend on it.
usage: python3 spectral.py LISTDIR"""
import sys, math
import numpy as np
from s033lib import signed_matrix, matmul, rank_exact, degs, gamma_inside, hsign, load_masks, mask_to_list

def full_matrix(n):
    return signed_matrix(list(range(1 << n)), n)

def check(S, n, exact_rank=True, sq=True):
    N = 1 << n
    Sset = set(S); T = [x for x in range(N) if x not in Sset]
    AS = np.array(signed_matrix(S, n), dtype=float) if S else np.zeros((0, 0))
    AT_int = signed_matrix(T, n); AT = np.array(AT_int, dtype=float)
    normS2 = max((abs(l) for l in np.linalg.eigvalsh(AS)), default=0.0) ** 2 if S else 0.0
    res = {'ok': True}
    dT = degs(T, n); dS = degs(S, n)
    gT = gamma_inside(T, n); gS = gamma_inside(S, n)
    # exact diagonal identities
    AT2 = matmul(AT_int, AT_int)
    for k, x in enumerate(T):
        if AT2[k][k] != dT[x]: res['ok'] = False
    if sq:
        AT4 = matmul(AT2, AT2)
        for k, x in enumerate(T):
            if AT4[k][k] != dT[x] ** 2 + gT[x]: res['ok'] = False
    if normS2 < n - 1e-9:
        D = (N // 2) - len(S)
        if exact_rank:
            R = rank_exact([[AT2[i][j] - (n if i == j else 0) for j in range(len(T))] for i in range(len(T))])
            if R != len(S): res['ok'] = False
        evT = np.sort(np.linalg.eigvalsh(AT)) if len(T) else np.array([])
        evS = np.sort(-np.linalg.eigvalsh(AS)) if len(S) else np.array([])
        pred = np.sort(np.concatenate([evS, np.full(D, math.sqrt(n)), np.full(D, -math.sqrt(n))]))
        if len(pred) != len(evT) or (len(evT) and np.max(np.abs(pred - evT)) > 1e-7): res['ok'] = False
        c = max(math.ceil(normS2 - 1e-9), 0)
        c = min(c, n)
        lhs1 = sum(max(c - dT[x], 0) for x in T); rhs1 = sum(c - dS[v] for v in S)
        lhs2 = sum(max(c * c - dT[x] ** 2 - gT[x], 0) for x in T); rhs2 = sum(c * c - dS[v] ** 2 - gS[v] for v in S)
        if lhs1 > rhs1 or (sq and lhs2 > rhs2): res['ok'] = False
        res.update(c=c, cdi1=(lhs1, rhs1), cdi2=(lhs2, rhs2), D=D)
        if len(S) == N // 2 and T and max(dT.values()) > normS2 + 1e-9: res['ok'] = False
        res['maxdegT'] = max(dT.values()) if T else 0
    res['normS2'] = normS2
    return res

def main():
    listdir = sys.argv[1]
    allok = True
    for n in range(1, 9):
        A = np.array(full_matrix(n), dtype=int)
        ok = np.array_equal(A @ A, n * np.eye(1 << n, dtype=int))
        print('(a) A_%d^2 = %d I: %s' % (n, n, ok)); allok &= ok
    # (b)-(d) on all subsets of Q4
    n = 4; N = 16; tested = 0; bad = 0; tight1 = 0
    for mask in range(1 << N):
        S = [v for v in range(N) if (mask >> v) & 1]
        r = check(S, n, exact_rank=False, sq=True)
        if 'D' in r:
            tested += 1
            tight1 += r['cdi1'][0] == r['cdi1'][1]
        bad += not r['ok']
    print('(b)-(d) on all 65536 subsets of Q4: %d with ||A_S||^2 < 4 tested (spectrum, CDI orders 1-2, exact-half degree bound); %d failures; CDI-1 tight in %d'
          % (tested, bad, tight1))
    allok &= bad == 0
    # Q5 snakes
    masks = load_masks(listdir + '/lf5_V14_k1.txt')
    n = 5; N = 32; bad = 0; worst1 = worst2 = None; rank_checked = 0
    for k, mk in enumerate(masks):
        S = mask_to_list(mk, N)
        r = check(S, n, exact_rank=(k % 64 == 0), sq=True)
        rank_checked += (k % 64 == 0)
        bad += not r['ok']
        g1 = r['cdi1'][1] - r['cdi1'][0]; g2 = r['cdi2'][1] - r['cdi2'][0]
        worst1 = g1 if worst1 is None else min(worst1, g1); worst2 = g2 if worst2 is None else min(worst2, g2)
    print('(b)-(c) on the 15360 Q5 snakes (c = 4; sum_S(4 - deg) = 2s+2 = 30): %d failures; min slack CDI-1 = %d, CDI-2 = %d; exact rank(A_T^2 - 5I) = 14 checked on %d snakes'
          % (bad, worst1, worst2, rank_checked))
    allok &= bad == 0
    # exact-half lists
    for name, n in (('half5_deg2.txt', 5), ('half6_2reg.txt', 6)):
        masks = load_masks(listdir + '/' + name)
        N = 1 << n; bad = 0; mx = 0; norms = set(); ncheck = 0
        for k, mk in enumerate(masks):
            S = mask_to_list(mk, N)
            r = check(S, n, exact_rank=False, sq=(n == 5))
            if 'D' not in r:
                norms.add(round(r['normS2'], 6)); continue
            ncheck += 1
            bad += not r['ok']; mx = max(mx, r['maxdegT'])
        print('(d) exact-half sets %s (%d sets, %d with ||A_S||^2 < %d): %d failures; max exterior degree %d (claim <= 4); norms^2 of the others: %s'
              % (name, len(masks), ncheck, n, bad, mx, sorted(norms)))
        allok &= bad == 0 and mx <= 4
    # (e) per-component spectra and gap corollary
    for n, step in ((5, 1), (7, 64), (8, 64)):
        masks = load_masks(listdir + '/lf5_V14_k1.txt')[::step]
        N = 1 << n; bad = 0; comp_hist = {}
        for mk in masks:
            S = mask_to_list(mk, 32); Ss = set(S); T = [x for x in range(N) if x not in Ss]
            dT = degs(T, n); tot = 0
            for C in components(T, n):
                ev = np.linalg.eigvalsh(np.array(signed_matrix(C, n), dtype=float))
                if any(2 + 1e-7 < abs(l) < math.sqrt(n) - 1e-7 or abs(l) > math.sqrt(n) + 1e-7 for l in ev): bad += 1
                mplus = sum(1 for l in ev if abs(l - math.sqrt(n)) < 1e-7); tot += mplus
                if max(dT[x] for x in C) >= 5 and mplus == 0: bad += 1
                comp_hist[mplus] = comp_hist.get(mplus, 0) + 1
            if tot != N // 2 - len(S): bad += 1
        print('(e) Q5 snakes in Q%d (%d snakes): per-component spectra in [-2,2] u {+-sqrt(n)}, deficit = sum of multiplicities, gap corollary: %d failures; components by multiplicity of sqrt(n): %s'
              % (n, len(masks), bad, dict(sorted(comp_hist.items()))))
        allok &= bad == 0
    # (f) 4-cycle rigidity and rigidity data on exact-half 2-regular sets
    for name, n in (('half5_deg2.txt', 5), ('half6_2reg.txt', 6)):
        masks = load_masks(listdir + '/' + name); N = 1 << n; data = {}; bad = 0
        for mk in masks:
            S = mask_to_list(mk, N)
            if any(d != 2 for d in degs(S, n).values()): continue        # 2-regular sets only
            Ss = set(S); T = [x for x in range(N) if x not in Ss]
            tS = tuple(sorted(len(c) for c in components(S, n))); tT = tuple(sorted(len(c) for c in components(T, n)))
            regT = all(d == 2 for d in degs(T, n).values())
            nrm = round(max(abs(l) for l in np.linalg.eigvalsh(np.array(signed_matrix(S, n), dtype=float))) ** 2, 6)
            key = (tS, tT, regT, nrm); data[key] = data.get(key, 0) + 1
            if set(tS) == {4} and not (regT and set(tT) == {4}): bad += 1
        print('(f) 2-regular exact halves of Q%d: %d failures of the 4-cycle rigidity corollary; (S components, T components, T 2-regular, ||A_S||^2): count = %s'
              % (n, bad, data))
        allok &= bad == 0
    print('ALL CHECKS PASS' if allok else 'FAILURE')

def components(S, n):
    Sset = set(S); seen = set(); out = []
    for v in S:
        if v in seen: continue
        st = [v]; seen.add(v); c = []
        while st:
            u = st.pop(); c.append(u)
            for i in range(n):
                w = u ^ (1 << i)
                if w in Sset and w not in seen: seen.add(w); st.append(w)
        out.append(c)
    return out

if __name__ == '__main__':
    main()
