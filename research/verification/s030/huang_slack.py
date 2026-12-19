"""S030 Lemma 6.3 calibration (computational evidence only, Q5 level).  Huang slack augmentation:
if lambda_max(A_n[S u A]) < sqrt(n) for the signed Huang matrix A_n, then |S| + |A| <= 2^(n-1).
For every 14-vertex snake of Q5 we compute the largest |A| <= 3 with lambda_max(A_5[S u A]) < sqrt(5) - 1e-9
(floating point; reported as evidence, not used in any proof).  The |A| = 3 test failing everywhere is Huang's
theorem itself (every 17-subset has lambda_max >= sqrt5) and serves as a sanity check of the matrix."""
import sys, os
from itertools import combinations
from collections import Counter
import numpy as np
from s030lib import *
def huang(n):
    A = np.zeros((1, 1))
    for k in range(1, n + 1):
        m = A.shape[0]; I = np.eye(m)
        A = np.block([[A, I], [I, -A]])
    return A
n = 5; A5 = huang(n); thr = np.sqrt(n) - 1e-9
assert np.allclose(A5 @ A5, n * np.eye(32))
def lam(S):
    idx = sorted(S); return np.linalg.eigvalsh(A5[np.ix_(idx, idx)])[-1]
LISTS = sys.argv[1]
def load(V, k):
    with open(os.path.join(LISTS, 'lf5_V%d_k%d.txt' % (V, k))) as f:
        return [frozenset(v for v in range(32) if int(l) >> v & 1) for l in f if l.strip()]
snakes = load(14, 1)
res = Counter()
for S in snakes:
    out = [v for v in range(32) if v not in S]
    best = 0
    for r in (1, 2, 3):
        if any(lam(S | set(A)) < thr for A in combinations(out, r)): best = r
        else: break
    res[best] += 1
print('Q5 14-vertex snakes (%d): distribution of max |A| (<=3) with lambda_max(A_5[S u A]) < sqrt5: %s' % (len(snakes), sorted(res.items())))
print('  (Huang: |S| + |A| <= 16, so |A| <= 2 for every 14-vertex set; |A| = 2 means the augmented bound is tight)')
