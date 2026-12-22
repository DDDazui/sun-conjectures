#!/usr/bin/env python3
"""Numerical verification for the proof of Conjecture 11.24 (cotangent determinant).

Claim (Sun, Conjecture 11.24).  For odd n > 1 and a primitive n-th root of
unity zeta,

    sum_{tau in D(n-1)} sgn(tau) prod_{j=1}^{n-1} (1+zeta^{j-tau(j)})/(1-zeta^{j-tau(j)})
        = (-1)^{(n-1)/2} ((n-2)!!)^2 / n,                                   (1)

equivalent (zeta = e^{2 pi i/n}) to the cotangent determinant identity

    det[ cot(pi(j-k)/n) ]_{1<=j,k<=n-1} = ((n-2)!!)^2 / n,   (diagonal 0).   (2)

This script checks, with the Python standard library only (complex doubles):
  * (2) for n = 3,5,...,21;
  * the eigenvalue formula  lambda_r = i(2r-n) (r=1..n-1), lambda_0 = 0;
  * the derangement-sum form (1) for n = 3,5,7,9 by explicit enumeration.
"""
import cmath
import math
from itertools import permutations


def cot(x):
    return cmath.cos(x) / cmath.sin(x)


def det(M):
    """Determinant of a complex matrix by Gaussian elimination with pivoting."""
    n = len(M)
    A = [list(row) for row in M]
    d = 1 + 0j
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(A[r][i]))
        if abs(A[piv][i]) < 1e-300:
            return 0j
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            d = -d
        d *= A[i][i]
        for r in range(i + 1, n):
            f = A[r][i] / A[i][i]
            if f != 0:
                for c in range(i, n):
                    A[r][c] -= f * A[i][c]
    return d


def double_factorial_odd(n):
    """(n-2)!! for odd n: 1*3*...*(n-2)."""
    r = 1
    for t in range(1, n - 1, 2):
        r *= t
    return r


def sign(perm):
    inv = 0
    for i in range(len(perm)):
        for j in range(i + 1, len(perm)):
            if perm[i] > perm[j]:
                inv += 1
    return -1 if inv % 2 else 1


def check_det():
    print("=== cotangent determinant (2) ===")
    ok = True
    for n in range(3, 22, 2):
        A = [[0j if j == k else cot(math.pi * (j - k) / n)
              for k in range(1, n)] for j in range(1, n)]
        d = det(A)
        dd = double_factorial_odd(n)
        ref = dd * dd / n
        rel = abs(d - ref) / ref
        print("  n=%2d  det=%.14g   ((n-2)!!)^2/n=%.14g   rel.err=%.2e"
              % (n, d.real, ref, rel))
        ok &= rel < 1e-9 and abs(d.imag) < 1e-9 * ref
    return ok


def check_eigenvalues():
    print("=== eigenvalue formula  lambda_r = i(2r-n) ===")
    ok = True
    for n in [5, 7, 9, 11]:
        w = cmath.exp(2j * math.pi / n)
        c = [0j] + [cot(math.pi * t / n) for t in range(1, n)]
        for r in range(n):
            lam = sum(c[t] * w ** (-r * t) for t in range(n))
            pred = 0 if r == 0 else 1j * (2 * r - n)
            if abs(lam - pred) > 1e-9:
                ok = False
                print("  MISMATCH n=%d r=%d: %s vs %s" % (n, r, lam, pred))
        print("  n=%2d  eigenvalues OK" % n)
    return ok


def check_derangement_sum():
    print("=== derangement-sum form (1) ===")
    ok = True
    for n in [3, 5, 7, 9]:
        w = cmath.exp(2j * math.pi / n)
        total = 0j
        cnt = 0
        for p in permutations(range(1, n)):
            if any(p[i] == i + 1 for i in range(n - 1)):
                continue
            cnt += 1
            pr = 1 + 0j
            for j in range(1, n):
                t = p[j - 1]
                pr *= (1 + w ** (j - t)) / (1 - w ** (j - t))
            total += sign(p) * pr
        dd = double_factorial_odd(n)
        ref = ((-1) ** ((n - 1) // 2)) * dd * dd / n
        rel = abs(total - ref) / abs(ref)
        print("  n=%2d  #derangements=%5d  sum=%.12g  rhs=%.12g  rel.err=%.2e"
              % (n, cnt, total.real, ref, rel))
        ok &= rel < 1e-9
    return ok


if __name__ == "__main__":
    ok = check_det()
    ok = check_eigenvalues() and ok
    ok = check_derangement_sum() and ok
    print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
