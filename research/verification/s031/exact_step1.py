"""Independent exact certificates for step 1 of the 239 note (high-degree classes have mass < 1).

From HiGHS duals, build integer Y (equality rows), Z >= 0 (inequality rows) and Q,
then verify in pure integer arithmetic over all 57,638 S012 profiles:
   lhs_P = sum_k Y_k a_eq[k,P] + sum_k Z_k a_ub[k,P]  >=  Q*[P in C]  for every P,
   obj   = sum_k Y_k b_eq[k]   + sum_k Z_k b_ub[k]    <   Q.
Then mass(C) <= obj/Q < 1 for every nonnegative solution, so 0 for integral ones.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import sys, json
from fractions import Fraction
import numpy as np
sys.path.insert(0, HERE)
import lp_mass as L
from scipy.optimize import linprog

Q = 10 ** 6
P = L.P
EQC = [L.V.eqcoef(*p) for p in P]
UBC = [L.V.coeff(*p) for p in P]


def exact_cert(case, cls, name):
    c = np.array([-1.0 if cls(p) else 0.0 for p in P])
    res = linprog(c, A_ub=L.A_ub, b_ub=L.b_ub, A_eq=L.A_eq, b_eq=L.b_eq_for(case), method='highs')
    assert res.status == 0
    Z = {k: max(0, int(round(-res.ineqlin.marginals[i] * Q))) for k, i in L.ub_rows.items()}
    Y = {k: int(round(-res.eqlin.marginals[i] * Q)) for k, i in L.eq_rows.items()}
    target = {('v', p, j): v for p in (0, 1) for j, v in enumerate((135 + p, 375, 16 * p, 119 + p))}
    target.update(M=184, t=0, double=case)

    def lhs_all():
        out = []
        for j, p in enumerate(P):
            s = sum(Y.get(k, 0) * v for k, v in EQC[j].items()) + sum(Z.get(k, 0) * v for k, v in UBC[j].items())
            out.append(s - (Q if cls(p) else 0))
        return out
    d = lhs_all()
    deficit = -min(d)
    if deficit > 0:  # every profile has coefficient 1 in exactly one count row
        Y[('v', 0, 0)] = Y.get(('v', 0, 0), 0) + deficit
        Y[('v', 1, 0)] = Y.get(('v', 1, 0), 0) + deficit
        d = lhs_all()
    assert min(d) >= 0 and all(z >= 0 for z in Z.values())
    obj = sum(Y[k] * target.get(k, 0) for k in Y) + sum(Z[k] * L.BOUNDS.get(k, 0) for k in Z)
    ok = obj < Q
    print(f'{name}: LP max {-res.fun:.6f}; exact integer certificate obj/Q = {Fraction(obj, Q)} = {obj / Q:.6f} '
          f'(deficit fixed {deficit}); min slack {min(d)}; VALID={ok}')
    return {'case': case, 'class': name, 'Q': Q, 'obj': obj,
            'Y': {str(k): v for k, v in Y.items() if v}, 'Z': {str(k): v for k, v in Z.items() if v}}


if __name__ == '__main__':
    certs = [exact_cert(0, lambda p: p[1] == 6, 'D>=4 r=6'),
             exact_cert(0, lambda p: p[1] >= 8, 'D>=4 r>=8'),
             exact_cert(2, lambda p: p[1] == 6, 'D=2 r=6'),
             exact_cert(2, lambda p: p[1] == 8, 'D=2 r=8'),
             exact_cert(2, lambda p: p[1] == 9, 'D=2 r=9')]
    json.dump(certs, open(os.path.join(HERE, 'logs', 'step1_certs.json'), 'w'), indent=0)
