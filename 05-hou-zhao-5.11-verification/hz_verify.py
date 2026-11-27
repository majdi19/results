"""Independent verifier for non-sum-free witnesses (shares no code with hz_search.py).

Each witness line: n m i1 i2 u v w   (m = modulus polynomial as integer, bit k = coeff of x^k; u,v,w field elements
as integers in the same basis). Checks, using sympy polynomials over GF(2):
  1. m has degree n and is irreducible over GF(2)  (sympy is_irreducible);
  2. u, v, w are F_2-linearly independent (all 7 nonzero combinations nonzero);
  3. the sum of f(x) = x^(1 + 2^i1 + 2^i2) over the 8 points of the subspace <u,v,w> is 0
     (direct evaluation: square-and-multiply with polynomial remainder mod m).
A zero sum over this 3-dimensional (affine) subspace means f is NOT 3rd-order sum-free on F_{2^n}.
Also checks that {0,i1,i2} is NOT ~_n {0,1,2} (independent re-implementation of the equivalence).

Usage: python hz_verify.py witnesses.txt
"""
import sys
from math import gcd
from sympy import Poly, GF as SymGF, symbols

X = symbols("X")


def to_poly(a):
    coeffs = [(a >> k) & 1 for k in range(max(a.bit_length(), 1))][::-1]
    return Poly(coeffs, X, modulus=2)


def from_poly(p):
    r = 0
    for (k,), c in p.terms():
        if int(c) % 2:
            r |= 1 << k
    return r


def power_mod(base, e, mod):
    result = Poly(1, X, modulus=2)
    b = base.rem(mod)
    while e:
        if e & 1:
            result = (result * b).rem(mod)
        b = (b * b).rem(mod)
        e >>= 1
    return result


def not_equiv(n, i1, i2):
    target = sorted([0, 1, 2])
    for a in range(n):
        if gcd(a, n) != 1:
            continue
        for b in range(n):
            if sorted({(a * t + b) % n for t in (0, i1, i2)}) == target:
                return False
    return True


def check(line):
    n, m, i1, i2, u, v, w = map(int, line.split())
    mod = to_poly(m)
    assert mod.degree() == n, "modulus degree"
    assert mod.is_irreducible, "modulus not irreducible"
    assert all(0 <= t < (1 << n) for t in (u, v, w))
    combos = [(a * u) ^ (b * v) ^ (c * w) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    assert len(set(combos)) == 8, "u,v,w dependent"
    d = 1 + 2 ** i1 + 2 ** i2
    total = Poly(0, X, modulus=2)
    for x in combos:
        total = (total + power_mod(to_poly(x), d, mod)).rem(mod)
    assert from_poly(total) == 0 if not total.is_zero else True, "sum nonzero"
    assert total.is_zero, "sum over subspace is nonzero"
    assert not_equiv(n, i1, i2), "triple is equivalent to {0,1,2}"
    return n, i1, i2


if __name__ == "__main__":
    seen = {}
    for line in open(sys.argv[1]):
        if line.strip() and not line.startswith("#"):
            n, i1, i2 = check(line)
            seen.setdefault(n, set()).add((i1, i2))
    for n in sorted(seen):
        print(f"n={n}: {len(seen[n])} triples verified NOT 3rd-order sum-free")
    print("ALL OK")
