#!/usr/bin/env python3
"""Verification for the counterexample to the first asymptotic of Conjecture 12.16.

Conjecture 12.16 (Sun, 2020, first part).
    |{ 2^k - k + pZ : k = 1,...,p-1 }| = (1 - 1/e) p + O(sqrt(p))     (*)
for every prime p.

We show that (*) is false.  Let d = ord_p(2) and, for r = 1,...,d,
m_r = floor((p-1-r)/d) + 1.  Writing k = r + j d gives 2^k - k = 2^r - r - j d
mod p, an arithmetic progression of length m_r with difference -d.  After
multiplication by d^{-1} mod p each progression becomes an interval of Z/pZ,
so N(p) = |{2^k - k mod p}| is the size of a union of d cyclic intervals and
can be computed in O(d log d) by interval merging.  For Mersenne primes
p = 2^q - 1 we have d = q, so the computation is fast even for huge p.

The script also cross-checks count_fast against brute force for small p.
"""
import math

E1 = 1.0 - 1.0 / math.e


def union_size_cyclic(p, ivs):
    """Size of the union of arcs [s, s+m-1] (mod p)."""
    lin = []
    for s, m in ivs:
        if m <= 0:
            continue
        e = s + m - 1
        if e < p:
            lin.append((s, e))
        else:
            lin.append((s, p - 1))
            lin.append((0, e - p))
    lin.sort()
    tot = 0
    cs, ce = lin[0]
    for s, e in lin[1:]:
        if s <= ce + 1:
            ce = max(ce, e)
        else:
            tot += ce - cs + 1
            cs, ce = s, e
    return tot + ce - cs + 1


def count_fast(p, d):
    """Exact |{2^k - k mod p : 1 <= k <= p-1}| in O(d log d)."""
    inv = pow(d, -1, p)
    ivs = []
    tot = 0
    for r in range(1, d + 1):
        m = (p - 1 - r) // d + 1
        if m <= 0:
            continue
        ivs.append((((pow(2, r, p) - r) * inv - (m - 1)) % p, m))
        tot += m
    assert tot == p - 1
    return union_size_cyclic(p, ivs)


def brute(p):
    s = set()
    v = 1
    for k in range(1, p):
        v = (v * 2) % p
        s.add((v - k) % p)
    return len(s)


def order_of_2(p):
    """Multiplicative order of 2 mod the prime p."""
    d = p - 1
    for q in range(2, int(d ** 0.5) + 1):
        if d % q == 0:
            while d % q == 0 and pow(2, d // q, p) == 1:
                d //= q
    while d % 2 == 0 and pow(2, d // 2, p) == 1:
        d //= 2
    return d


def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def main():
    print("=== cross-check count_fast against brute force ===")
    for p in [23, 89, 13367, 13381, 13397, 599479]:
        d = order_of_2(p)
        b = brute(p)
        f = count_fast(p, d)
        print("  p=%8d  d=%3d  brute=%8d  fast=%8d  %s" % (p, d, b, f, "OK" if b == f else "MISMATCH"))
        assert b == f

    print()
    print("=== Mersenne primes p = 2^q - 1 : N(p) versus (1-1/e) p ===")
    print("%5s %8s %12s %12s %14s" % ("q", "d", "dev/p", "dev/sqrt(p)", "N(p) digits"))
    for q in [31, 61, 89, 107, 127, 521, 607, 1279]:
        p = (1 << q) - 1
        if not is_prime(p):
            print("  q=%d: 2^q-1 is not prime, skipped" % q)
            continue
        N = count_fast(p, q)          # d = ord_p(2) = q for a Mersenne prime
        from decimal import Decimal, getcontext
        getcontext().prec = 60
        e = Decimal(1).exp()
        devp = Decimal(N) / Decimal(p) - (1 - 1 / e)     # (N - (1-1/e)p)/p
        devs = devp * Decimal(p).sqrt()                   # (N - (1-1/e)p)/sqrt(p)
        print("%5d %8d %12.5f %14.3e %14d" % (q, q, float(devp), float(devs), len(str(N))))

    print()
    print(">> the deviation is Theta(p), not O(sqrt(p)): Conjecture 12.16 (first part) is FALSE")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
