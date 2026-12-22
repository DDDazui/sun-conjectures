#!/usr/bin/env python3
"""Verification for the counterexamples to Conjecture 12.20.

Conjecture 12.20 (Sun, 2020).  If A = {a_s + n_s Z}_{s=1}^k covers every
integer at least m times (m a positive integer), then some I subset of
{1,...,k} satisfies sum_{s in I} 1/n_s = m.

We verify:
  (1) the infinite family A_q for every prime q == 5 (mod 6) in the range
      5 <= q <= 83:  coverage, minimum multiplicity 1, reciprocal sum
      (13q - 5)/(6q), and: no subset of reciprocals sums to 1;
  (2) the smallest counterexample (q = 5, L = 30, k = 8).
"""
from fractions import Fraction
from math import gcd


def lcm_list(A):
    L = 1
    for a, n in A:
        L = L * n // gcd(L, n)
    return L


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def build_xq(q):
    """The unique x mod 6q with x = 1 (q), x = 2 (3), x = 1 (2)."""
    for x in range(6 * q):
        if x % q == 1 and x % 3 == 2 and x % 2 == 1:
            return x
    raise AssertionError


def family(q, c=1):
    """A_q: exclude the class c (mod q) instead of 1 (mod q)."""
    x = next(x for x in range(6 * q) if x % q == c and x % 3 == 2 and x % 2 == 1)
    A = [(0, 2), (0, 3), (1, 3)] + [(j, q) for j in range(q) if j != c] + [(x, 6 * q)]
    return A, x


def check_family(q, c=1):
    A, xq = family(q, c)
    L = lcm_list(A)
    assert L == 6 * q
    mult = [0] * L
    for a, n in A:
        for t in range(a % n, L, n):
            mult[t] += 1
    cover = min(mult) >= 1
    # subset sums: a copies of 1/2 (a=0..1), b of 1/3 (0..2), c of 1/q (0..q-1),
    # d of 1/(6q) (0..1)
    has_one = False
    for a in range(2):
        for b in range(3):
            for cc in range(q):
                for d in range(2):
                    if Fraction(a, 2) + Fraction(b, 3) + Fraction(cc, q) + Fraction(d, 6 * q) == 1:
                        has_one = True
    total = Fraction(1, 2) + Fraction(2, 3) + Fraction(q - 1, q) + Fraction(1, 6 * q)
    assert total == Fraction(13 * q - 5, 6 * q)
    return cover, min(mult), has_one, total


def check_smallest():
    """The minimal counterexample (L, k) = (30, 8): family with q=5, c=4."""
    A, xq = family(5, 4)
    assert xq == 29
    assert sorted(A) == sorted([(0, 2), (0, 3), (1, 3), (0, 5), (1, 5), (2, 5), (3, 5), (29, 30)])
    L = 30
    mult = [0] * L
    for a, n in A:
        for t in range(a % n, L, n):
            mult[t] += 1
    private = []
    for a, n in A:
        p = next(t for t in range(a % n, L, n) if mult[t] == 1)
        private.append(p)
    S = set()
    for mask in range(1 << len(A)):
        S.add(sum(Fraction(1, A[i][1]) for i in range(len(A)) if mask >> i & 1) % 1)
    ints = sorted(s for s in S if s.denominator == 1)
    return A, mult, private, S, ints


def main():
    print("=== 12.20: infinite family (q == 5 mod 6 prime) ===")
    for q in [5, 11, 17, 23, 29, 41, 47, 53, 59, 71, 83]:
        if not is_prime(q) or q % 6 != 5:
            continue
        cover, mn, has_one, total = check_family(q)
        print("  q=%2d  L=%3d  cover=%s  min_mult=%d  sum=%s  has_subset_sum_1=%s"
              % (q, 6 * q, cover, mn, total, has_one))
        assert cover and mn == 1 and not has_one
    print("  (q == 1 mod 6 behaves differently:)")
    for q in [7, 13, 19]:
        cover, mn, has_one, total = check_family(q)
        print("  q=%2d  cover=%s  sum=%s  has_subset_sum_1=%s" % (q, cover, total, has_one))
    print()
    print("=== 12.20: the minimal counterexample (L,k) = (30,8) ===")
    A, mult, private, S, ints = check_smallest()
    print("  A =", A)
    print("  multiplicity vector:", mult)
    print("  min = %d, max = %d, private points = %s" % (min(mult), max(mult), private))
    print("  |S(A)| = %d,  sum n_s = %d" % (len(S), sum(n for a, n in A)))
    print("  integer values taken by subset sums:", [str(x) for x in ints])
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
