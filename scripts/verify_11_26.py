#!/usr/bin/env python3
"""Exact numerical verification of Theorem 1.1 of proof_11_26.tex.

For every prime p == 3 (mod 4), 3 <= p <= 139, we check with exact rational
arithmetic that

    det(J + M) = 1,     det(2J + M) = 2,     det(xJ + M) = x  (x = 0,1,2,3)
    det[chi(i-j)]_{0<=i,j<=m} = 1.

Here m = (p-1)/2, M = (chi(i-j))_{1<=i,j<=m} and J is the all-ones matrix.
Everything is done with fractions.Fraction, so there is no floating point.
"""
from fractions import Fraction


def chi(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def det(A):
    """Exact determinant by Gaussian elimination over the rationals."""
    n = len(A)
    B = [[Fraction(x) for x in row] for row in A]
    d = Fraction(1)
    for i in range(n):
        piv = None
        for r in range(i, n):
            if B[r][i] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != i:
            B[i], B[piv] = B[piv], B[i]
            d = -d
        d *= B[i][i]
        inv = B[i][i]
        for r in range(i + 1, n):
            f = B[r][i] / inv
            if f:
                for c in range(i, n):
                    B[r][c] -= f * B[i][c]
    return d


def primes_3_mod_4(limit):
    out = []
    for n in range(3, limit + 1, 2):
        if n % 4 != 3:
            continue
        if all(n % q for q in range(3, int(n ** 0.5) + 1, 2)):
            out.append(n)
    return out


def main():
    ps = primes_3_mod_4(139)
    print("primes p == 3 (mod 4), p <= 139:", ps)
    ok = True
    for p in ps:
        m = (p - 1) // 2
        M = [[chi(i - j, p) for j in range(1, m + 1)] for i in range(1, m + 1)]
        for x in (0, 1, 2, 3):
            A = [[(x + M[i][j]) for j in range(m)] for i in range(m)]
            if det(A) != x:
                print("FAIL: det(xJ+M) != x for p=%d x=%d" % (p, x))
                ok = False
        L = [[chi(i - j, p) for j in range(0, m + 1)] for i in range(0, m + 1)]
        dL = det(L)
        if dL != 1:
            print("FAIL: det[chi(i-j)]_{0..m} != 1 for p=%d: got %s" % (p, dL))
            ok = False
        print("  p=%3d  m=%2d  det(J+M)=%s   det(2J+M)=%s   det[chi(i-j)]_{0..m}=%s"
              % (p, m, det([[1 + M[i][j] for j in range(m)] for i in range(m)]),
                 det([[2 + M[i][j] for j in range(m)] for i in range(m)]), dL))
    print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")


if __name__ == "__main__":
    main()
