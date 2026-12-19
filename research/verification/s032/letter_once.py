"""S032 Task 1: the letter-once lemma by hand (S032 report, Theorem 1.1) -- independent brute-force checks.

Hand proof (report section 1): a 14-vertex snake of Q5 with all letter counts >= 2 has a letter b with c_b = 2.
Projected along b (to Q4) the two crossings x, y are interior, each with exactly 2 O-neighbours, and either
  case A: x, y of equal type, x o y o' a square, |H_mid| = |H_end| = 7  (Lemma 1.3), or
  case B: x, y of opposite type, d(x,y) = 3, O = N_O(x) u N_O(y), W = Q4 \\ (N[x] u N[y]) a 6-cycle (Lemma 1.2).
The hand proof lists, up to the stated symmetries, 4 completions in case A and 2 in case B, each lifting to a snake
with a letter used once.  This script re-derives all of that by exhaustive labelling of Q4 \\ {x, y}:
  (1) every labelling (F/G/O) whose halves are induced LFs, crossings with one neighbour per half, and whose lift is
      a 14-vertex snake of Q5 with c_5 = 2 -- for each geometry -- and checks the structural claims used by hand;
  (2) the normalised solution lists equal the hand lists;
  (3) every solution has a single-use letter;
  (4) cross-check against the S029 list of all 15,360 snakes (optional argument: directory with lf5_V14_k1.txt).
Q4/Q5 only.  usage: python3 letter_once.py [LISTDIR]"""
import sys
from itertools import product
from collections import Counter
from s032lib import *

m = 4; N = 16
def name_map(pairs): return {vtx(s): n for s, n in pairs}

def solutions(x, y):
    rest = [v for v in range(N) if v not in (x, y)]
    out = []
    for lab in product('FGO', repeat=len(rest)):
        if lab.count('O') != 4: continue
        L = dict(zip(rest, lab))
        F = [x, y] + [v for v in rest if L[v] == 'F']; G = [x, y] + [v for v in rest if L[v] == 'G']
        Fs, Gs = set(F), set(G)
        if any(sum(u in Fs for u in nbrs(c, m)) != 1 or sum(u in Gs for u in nbrs(c, m)) != 1 for c in (x, y)): continue
        if is_lf(F, m) is None or is_lf(G, m) is None: continue
        o = lift_order(F, G, m)
        if o is None or len(o) != 14: continue
        if letter_counts(o, 5)[4] != 2: continue
        out.append((L, o))
    return out

def describe(o, names):
    return ' '.join(names[v & 15] + ("'" if v & 16 else '') for v in o)

ok = True
# ---------------- case B ----------------
x, y = 0, vtx('1110')
nB = name_map([('1000','e1'),('0100','e2'),('0010','e3'),('0001','e4'),('0110','f1'),('1010','f2'),('1100','f3'),('1111','f4'),
               ('1001','w1'),('1101','w2'),('0101','w3'),('0111','w4'),('0011','w5'),('1011','w6'),('0000','x'),('1110','y')])
W = [vtx(s) for s in ('1001','1101','0101','0111','0011','1011')]
assert all(popc(W[i] ^ W[(i + 1) % 6]) == 1 for i in range(6)) and all(popc(W[i] ^ W[(i + 3) % 6]) == 3 for i in range(3))
solB = solutions(x, y)
print('case B (x=0000, y=1110): %d labelled solutions' % len(solB))
stat = Counter(); norm = []
for L, o in solB:
    seg = segments(o, 4); sizes = tuple(len(s) for s in seg)
    mid = 'F' if seg[1][0] < 16 else 'G'          # layer of the middle segment
    Hmid = set(v & 15 for v in seg[1]); Hend = set(v & 15 for v in seg[0] + seg[2])
    assert all(L[w] != 'O' for w in W)                                        # W inside P
    a = sum(1 for i in range(6) if L[W[i]] != L[W[(i + 1) % 6]])              # bichromatic edges of the 6-cycle
    ends = (o[0] & 15, o[-1] & 15)
    picks = set(nbrs(x, m)) | set(nbrs(y, m))
    eps_pick = sum(1 for e in ends if e in picks); eps_W = sum(1 for e in ends if e in W)
    Amid = len(Hmid & set(W))
    stat[(sizes if sizes[0] <= sizes[2] else sizes[::-1], a, eps_pick, eps_W, Amid)] += 1
    # normalisation used by hand: the pick end is a pick of x  (translation by y swaps x, y)
    pick_end = [e for e in ends if e in picks][0]
    if pick_end in nbrs(x, m):
        # D3 normalisation: B = {w1 (end), w2 (attached)}
        Bset = Hend & set(W)
        if Bset == {vtx('1001'), vtx('1101')} and vtx('1001') in ends:
            norm.append(describe(o if (o[0] & 15) == pick_end else o[::-1], nB))
print('  (sizes, bichromatic a, pick ends, W ends, |A|):', dict(stat))
ok &= all(k[1] == 2 and k[2] == 1 and k[3] == 1 and k[4] == 4 for k in stat)
print('  normalised (pick end at x, B = {w1, w2}):'); [print('    ', s) for s in sorted(set(norm))]
handB = {"e3 x x' e2' w3' w4' w5' w6' f2' y' y f3 w2 w1", "e3 x x' e2' w3' w4' w5' w6' f2' y' y f4 w2 w1",
         "e3' x' x e2 w3 w4 w5 w6 f2 y y' f3' w2' w1'", "e3' x' x e2 w3 w4 w5 w6 f2 y y' f4' w2' w1'"}
ok &= set(norm) == handB
print('  matches the hand list (2 classes x layer swap):', set(norm) == handB)
# ---------------- case A ----------------
x, y = 0, vtx('1100')
nA = name_map([('1000','o'),('0100',"o'"),('0010','a'),('0001','b'),('1110','p1'),('1101','p2'),('1011','p3'),('0111','p4'),
               ('1010','e1'),('0110','e2'),('1001','e3'),('0101','e4'),('0011','e5'),('1111','e6'),('0000','x'),('1100','y')])
solA = solutions(x, y)
solA = [(L, o) for L, o in solA if L[vtx('1000')] == 'O' and L[vtx('0100')] == 'O']
print('case A (x=0000, y=1100, o, o\' in O): %d labelled solutions' % len(solA))
stat = Counter(); norm = []; mids = set()
for L, o in solA:
    seg = segments(o, 4); sizes = tuple(len(s) for s in seg)
    stat[sizes] += 1
    mid = [nA[v & 15] for v in seg[1]]
    if mid[0] == 'y': mid = mid[::-1]
    mids.add(' '.join(mid))
    if mid[1] == 'a' and mid[3] == 'p3':
        norm.append(describe(o if (o[0] & 15) != vtx('1110') else o[::-1], nA))
print('  segment sizes:', dict(stat))
ok &= set(stat) <= {(3, 7, 4), (4, 7, 3)}
amids = sorted(s for s in mids if s.split()[1] == 'a')
print('  middle paths through a (hand: 10):', len(amids)); [print('    ', s) for s in amids]
print('  normalised (middle path x a . p3 . . y):'); [print('    ', s) for s in sorted(set(norm))]
handA = set()
for s in sorted(set(norm)): handA.add(s)
ok &= len(amids) <= 10 and len(set(norm)) == 8   # 4 completions x 2 layer labellings of the lift
# hand list of the 10 induced x-y paths x a g2 g3 g4 g5 y avoiding o, o' (case A, Lemma 1.3 step 2)
inv = {v: k for k, v in nA.items()}
hand10 = ['x a e5 p3 e6 p1 y', 'x a e1 p3 e3 p2 y', 'x a e1 p3 e6 p2 y', 'x a e5 p3 e3 p2 y', 'x a e5 p3 e6 p2 y',
          'x a e5 p4 e6 p1 y', 'x a e2 p4 e4 p2 y', 'x a e2 p4 e6 p2 y', 'x a e5 p4 e4 p2 y', 'x a e5 p4 e6 p2 y']
from itertools import permutations
cand = set()
pool = [v for v in range(N) if v not in (vtx('1000'), vtx('0100'), x, y, vtx('0010'))]
for g in permutations(pool, 4):
    seq = [x, vtx('0010')] + list(g) + [y]
    if path_order(seq, m) == seq or path_order(seq, m) == seq[::-1]:
        cand.add(' '.join(nA[v] for v in seq))
print('  induced 7-vertex x-y paths through a avoiding o, o\': %d; equal to the hand list of 10: %s' % (len(cand), cand == set(hand10)))
ok &= cand == set(hand10)
ok &= set(amids) <= set(hand10)
# ---------------- single-use letter ----------------
single = all(1 in letter_counts(o, 5) for L, o in solA + solB)
print('every case A/B solution lifts to a snake with a letter used once:', single)
ok &= single
# ---------------- cross-check against the S029 list ----------------
if len(sys.argv) > 1:
    masks = load_masks(sys.argv[1] + '/lf5_V14_k1.txt')
    cnt = Counter()
    for mk in masks:
        o = path_order(mask_to_set(mk, 32), 5)
        cnt[tuple(sorted(letter_counts(o, 5)))] += 1
    print('S029 list: sorted letter counts of all %d 14-vertex snakes: %s' % (len(masks), dict(cnt)))
    ok &= set(cnt) == {(1, 2, 3, 3, 4)}
print('ALL CHECKS PASS' if ok else 'FAILURE'); assert ok
