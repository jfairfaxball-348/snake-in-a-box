"""S029 Q6 case c=2 (snake and coil): data for the hand certificate of section 4.4.
For each Aut(Q5)-class of 14-vertex snakes H with ends x,y: U' = Q5 minus (H u N(x) u N(y)) is forced into Hb
(Lemma 4.3: O = N_O(x) u N_O(y)).  Print U', its degree-3 vertices, its components, and the final choices."""
import sys
from s029lib import *
n = 5
reps = orbit_reps([int(l) for l in open(sys.argv[1] + '/lf5_V14_k1.txt')], n)
for i, hm in enumerate(reps):
    H = mask_to_set(hm, n); x, y = end_vertices(H, n)
    order = [x]
    while len(order) < 14:
        order.append(next(u for u in nbrs(order[-1], n) if u in H and u not in order))
    Up = set(range(32)) - H - set(nbrs(x, n)) - set(nbrs(y, n))
    deg = {v: sum(1 for u in nbrs(v, n) if u in Up) for v in Up}
    st = lf_struct(Up, n)
    print('class %d: H = %s' % (i + 1, '-'.join(bits(v, n) for v in order)))
    print('   d(x,y)=%d, |U\'|=%d, degree-3 vertices of U\': %s' % (bin(x ^ y).count('1'), len(Up),
          [bits(v, n) for v in sorted(Up) if deg[v] >= 3]))
    if st is not None:
        comps = {}
        for v in Up: comps.setdefault(st[2][v], []).append(bits(v, n))
        print('   U\' is a linear forest with components:', sorted(comps.values(), key=len))
        fx = [u for u in nbrs(x, n) if u not in H]; fy = [u for u in nbrs(y, n) if u not in H]
        for mode in ('snake', 'coil'):
            for a in fx:
                for b in fy:
                    Hb = Up | {x, y, a, b}
                    s2 = lf_struct(Hb, n)
                    why = 'deg>=3 at %s' % [bits(v, n) for v in sorted(Hb) if sum(1 for u in nbrs(v, n) if u in Hb) >= 3] if s2 is None else \
                          ('k=%d; ' % s2[1]) + (glue_ok(H, Hb, n, mode) or 'GLUES')
                    print('   %s: f_x=%s f_y=%s -> %s' % (mode, bits(a, n), bits(b, n), why))
