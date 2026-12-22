#!/usr/bin/env python3
"""Verification for the counterexamples to Conjectures 12.18(i), 12.18(ii)
and 12.19 (Sun, New Conjectures in Number Theory and Combinatorics, 2021).

Notation.  A = {a_s + n_s Z}_{s=1}^k is a covering system if every integer is
covered at least once; it is *minimal* if no proper subfamily covers Z.
    S(A)         = { {sum_{s in I} 1/n_s} : I subset {1..k} }   (fractional parts)
    S(m_1,...,m_k) = { {sum_{s in I} m_s/n_s} : I subset {1..k} }
"""
from fractions import Fraction
from math import gcd
from itertools import product


def lcm_list(A):
    L = 1
    for a, n in A:
        L = L * n // gcd(L, n)
    return L


def multiplicity(A, L):
    mult = [0] * L
    for a, n in A:
        for x in range(a % n, L, n):
            mult[x] += 1
    return mult


def private_points(A, L):
    """One point covered by class s and by no other class (None if none)."""
    mult = multiplicity(A, L)
    out = []
    for a, n in A:
        out.append(next((x for x in range(a % n, L, n) if mult[x] == 1), None))
    return out


def is_minimal(A, L):
    if min(multiplicity(A, L)) == 0:
        return False
    return all(p is not None for p in private_points(A, L))


def S_set(A, m=None):
    k = len(A)
    if m is None:
        m = [1] * k
    out = set()
    for mask in range(1 << k):
        s = Fraction(0)
        for i in range(k):
            if mask >> i & 1:
                s += Fraction(m[i], A[i][1])
        out.add(s - int(s))
    return out


# ---------------------------------------------------------------------------
# 12.18 (i):  |S(A)| <= n_1 + ... + n_k  for every minimal covering system.
# Counterexample: L = 60, k = 9, sum n_s = 52 < |S(A)| = 60.
# ---------------------------------------------------------------------------
A1 = ((0, 3), (1, 3), (2, 4), (0, 5), (3, 5), (1, 5), (2, 5), (9, 10), (8, 12))


def check_12_18_i():
    L = lcm_list(A1)
    mult = multiplicity(A1, L)
    priv = private_points(A1, L)
    S = S_set(A1)
    print("=== 12.18(i) counterexample ===")
    print("A =", list(A1))
    print("L =", L, " k =", len(A1), " mult min/max =", min(mult), max(mult))
    print("private points =", priv)
    print("minimal:", is_minimal(A1, L))
    print("sum n_s =", sum(n for a, n in A1), " |S(A)| =", len(S))
    assert L == 60 and min(mult) == 1 and is_minimal(A1, L)
    assert sum(n for a, n in A1) == 52 and len(S) == 60
    assert sum(n for a, n in A1) < len(S)
    print(">> 12.18(i) is FALSE\n")


# ---------------------------------------------------------------------------
# 12.18 (ii):  1/d in S(A)  =>  {r/d : 0<=r<d} subset S(A).
# Counterexample: L = 20, k = 7, d = 20:  1/20 in S(A) but 3/20 not in S(A).
# ---------------------------------------------------------------------------
A2 = ((0, 4), (1, 5), (2, 4), (3, 5), (0, 5), (7, 10), (9, 10))


def check_12_18_ii():
    L = lcm_list(A2)
    mult = multiplicity(A2, L)
    priv = private_points(A2, L)
    S = S_set(A2)
    print("=== 12.18(ii) counterexample ===")
    print("A =", list(A2))
    print("L =", L, " k =", len(A2), " mult max =", max(mult), " private =", priv)
    print("minimal:", is_minimal(A2, L))
    print("1/20 in S:", Fraction(1, 20) in S, " 3/20 in S:", Fraction(3, 20) in S)
    print("|S| =", len(S), " missing r/20:",
          [r for r in range(20) if Fraction(r, 20) not in S])
    # witness for 1/20: 1/4 + 1/5 + 1/5 + 1/5 + 1/10 + 1/10 = 21/20
    assert Fraction(1, 4) + 3 * Fraction(1, 5) + 2 * Fraction(1, 10) == Fraction(21, 20)
    assert Fraction(1, 4) + Fraction(1, 5) + Fraction(1, 5) + Fraction(1, 5) + Fraction(1, 10) + Fraction(1, 10) == Fraction(21, 20)
    assert Fraction(1, 20) in S and Fraction(3, 20) not in S
    assert is_minimal(A2, L) and len(S) == 19
    print(">> 12.18(ii) is FALSE\n")


# ---------------------------------------------------------------------------
# 12.19:  |S(m_1,...,m_k)| does not depend on the units m_s.
# Counterexample: L = 18, k = 6 -- an exact (disjoint) covering system.
# ---------------------------------------------------------------------------
A3 = ((0, 3), (1, 6), (2, 9), (4, 6), (5, 9), (8, 9))


def check_12_19():
    L = lcm_list(A3)
    mult = multiplicity(A3, L)
    print("=== 12.19 counterexample ===")
    print("A =", list(A3))
    print("L =", L, " k =", len(A3), " multiplicity vector =", mult)
    assert L == 18 and all(v == 1 for v in mult)     # exact covering system
    units = [[m for m in range(1, n) if gcd(m, n) == 1] for a, n in A3]
    from collections import defaultdict
    sizes = defaultdict(list)
    for ms in product(*units):
        sizes[len(S_set(A3, list(ms)))].append(ms)
    print("number of unit tuples:", sum(len(v) for v in sizes.values()))
    print("distinct |S(m)| values:", sorted(sizes))
    for sz in sorted(sizes):
        print("   |S| = %2d : %d tuples; e.g. %s" % (sz, len(sizes[sz]), sizes[sz][0]))
    assert sorted(sizes) == [16, 17, 18]
    assert sizes[16][0] == (1, 1, 1, 1, 1, 1)
    print(">> 12.19 is FALSE\n")


if __name__ == "__main__":
    check_12_18_i()
    check_12_18_ii()
    check_12_19()
    print("ALL CHECKS PASSED")
