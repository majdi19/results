"""Stdlib-only checker for Hou-Zhao Conjecture 5.11 certificates (no third-party libraries).

Each line of a certificate file:  n m i1 i2 u v w
  n      field degree; the field is F_2[x]/(m(x)) = F_{2^n}
  m      modulus polynomial as an integer (bit k = coefficient of x^k), degree n
  i1,i2  0 < i1 < i2 < n, the function is f(X) = X^(1 + 2^i1 + 2^i2)
  u,v,w  field elements as integers (bit k = coefficient of x^k)
Checks: m irreducible (Rabin test); u,v,w linearly independent over F_2; {0,i1,i2} not equivalent to {0,1,2} under
x -> a x + b on Z_n (gcd(a,n)=1); and sum_{x in <u,v,w>} f(x) = 0. The zero sum over this 3-dimensional subspace
shows f is NOT 3rd-order sum-free on F_{2^n}.

Usage: python check_certificates.py certificates.txt [--expect-all-pairs N1 N2]
  --expect-all-pairs N1 N2 additionally checks that every non-equivalent pair (i1,i2) with N1 <= n <= N2 is covered.
"""
import sys
from math import gcd


def clmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def reduce(a, m):
    dm = m.bit_length()
    while a.bit_length() >= dm:
        a ^= m << (a.bit_length() - dm)
    return a


def polygcd(a, b):
    while b:
        a, b = b, reduce(a, b)
    return a


def is_irreducible(m):
    n = m.bit_length() - 1
    # Rabin: x^(2^n) = x mod m, and gcd(x^(2^(n/p)) - x, m) = 1 for each prime p | n
    def x_pow_2k(k):
        t = 2
        for _ in range(k):
            t = reduce(clmul(t, t), m)
        return t
    if x_pow_2k(n) != 2:
        return False
    primes = [p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))]
    return all(polygcd(m, x_pow_2k(n // p) ^ 2) == 1 for p in primes)


def power(x, e, m):
    r = 1
    while e:
        if e & 1:
            r = reduce(clmul(r, x), m)
        x = reduce(clmul(x, x), m)
        e >>= 1
    return r


def equivalent_to_012(n, i1, i2):
    for a in range(1, n):
        if gcd(a, n) == 1:
            for b in range(n):
                if sorted((a * t + b) % n for t in (0, i1, i2)) == [0, 1, 2]:
                    return True
    return False


def main():
    covered = set()
    irreducible_ok = {}
    count = 0
    for line in open(sys.argv[1]):
        if not line.strip() or line.startswith("#"):
            continue
        n, m, i1, i2, u, v, w = map(int, line.split())
        assert m.bit_length() - 1 == n
        if m not in irreducible_ok:
            irreducible_ok[m] = is_irreducible(m)
        assert irreducible_ok[m], f"modulus not irreducible: {line}"
        assert 0 < i1 < i2 < n
        pts = {a ^ b ^ c for a in (0, u) for b in (0, v) for c in (0, w)}
        assert len(pts) == 8 and max(pts) < (1 << n), f"u,v,w not independent: {line}"
        assert not equivalent_to_012(n, i1, i2), f"triple equivalent to {{0,1,2}}: {line}"
        d = 1 + (1 << i1) + (1 << i2)
        s = 0
        for x in pts:
            s ^= power(x, d, m)
        assert s == 0, f"sum is nonzero: {line}"
        covered.add((n, i1, i2))
        count += 1
    print(f"OK: {count} certificates valid; n from {min(c[0] for c in covered)} to {max(c[0] for c in covered)}")
    if "--expect-all-pairs" in sys.argv:
        k = sys.argv.index("--expect-all-pairs")
        N1, N2 = int(sys.argv[k + 1]), int(sys.argv[k + 2])
        need = {(n, a, b) for n in range(N1, N2 + 1) for a in range(1, n) for b in range(a + 1, n)
                if not equivalent_to_012(n, a, b)}
        missing = need - covered
        assert not missing, f"{len(missing)} pairs missing, e.g. {sorted(missing)[:5]}"
        print(f"OK: all {len(need)} non-equivalent pairs (i1,i2) with {N1} <= n <= {N2} are covered")


if __name__ == "__main__":
    main()
