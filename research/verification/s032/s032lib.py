"""S032 shared library (pure Python, deterministic).  Reuses the S030/S031 conventions verbatim:
vertices of Q_n are integers 0..2^n-1, bit i = coordinate i+1, bit strings printed coordinate 1 first."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 's031'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 's030'))
from s031lib import *          # noqa: F401,F403  (nbrs, par, bits, vtx, components, is_lf, glue, popc, autos, path_order, ...)
from s030lib import glue       # noqa: F401

def lift_order(F, G, m):
    """T = F x {0} u G x {1} in Q_{m+1}; return its path order if T induces a path, else None"""
    T = set(F) | set(v | (1 << m) for v in G)
    return path_order(T, m + 1)

def segments(order, b):
    """cut a path order at its b-edges"""
    seg = []; cur = [order[0]]
    for a, c in zip(order, order[1:]):
        if (a ^ c) == (1 << b): seg.append(cur); cur = [c]
        else: cur.append(c)
    seg.append(cur); return seg
