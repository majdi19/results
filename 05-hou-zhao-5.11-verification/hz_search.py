"""Hou-Zhao Conjecture 5.11 (arXiv 2609.31489): f(X) = X^(1 + 2^i1 + 2^i2) on F_{2^n} is 3rd-order sum-free
iff {0,i1,i2} ~_n {0,1,2}  (~ : affine map x -> a x + b on Z_n, gcd(a,n)=1).

Method (search side). f has algebraic degree 3, so the sum of f over the 3-flat y + <u,v,w> equals the symmetric
trilinear form T(u,v,w) = sum over the 6 assignments of (u,v,w) to the exponents (1, 2^i1, 2^i2). By homogeneity
we may take u = 1; then L_v(w) = T(1,v,w) is F_2-linear in w and its kernel contains <1, v>. f is sum-free iff
rank L_v = n - 2 for every v outside F_2. A non-sum-free witness is (1, v, w) with w in ker L_v \\ <1,v>.

Usage:
  python hz_search.py count n i1 i2           # number of v in F_{2^n} with rank L_v < n-2, plus 2 (Table 1 calibration)
  python hz_search.py witnesses N1 N2 [out]   # for every n in [N1,N2], every non-equivalent (i1,i2): find a witness
"""
import os
import random
import sys
from math import gcd

# ---------- GF(2^n) arithmetic: ints as bit vectors, modulus poly with top bit 2^n ----------

def pmod(a, m):
    dm = m.bit_length() - 1
    while a.bit_length() - 1 >= dm:
        a ^= m << (a.bit_length() - 1 - dm)
    return a


def pmul_raw(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def irreducible(m):
    """Rabin/Ben-Or: m of degree n irreducible over F2 iff gcd(x^(2^i) - x, m) = 1 for i = 1..n//2."""
    n = m.bit_length() - 1
    x = 2
    t = x
    for _ in range(n // 2):
        t = pmod(pmul_raw(t, t), m)
        if pgcd(t ^ x, m) != 1:
            return False
    return True


def find_modulus(n):
    # lowest-weight: trinomials x^n + x^k + 1, then pentanomials
    for k in range(1, n):
        m = (1 << n) | (1 << k) | 1
        if irreducible(m):
            return m
    for a in range(1, n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                m = (1 << n) | (1 << c) | (1 << b) | (1 << a) | 1
                if irreducible(m):
                    return m
    raise ValueError(n)


class GF:
    def __init__(self, n):
        self.n = n
        self.m = find_modulus(n)

    def mul(self, a, b):
        return pmod(pmul_raw(a, b), self.m)

    def frob(self, a, k):  # a^(2^k)
        for _ in range(k % self.n):
            a = self.mul(a, a)
        return a


def T(F, i, j, u, v, w):
    fr = F.frob
    terms = [(u, v, w), (u, w, v), (v, u, w), (v, w, u), (w, u, v), (w, v, u)]
    s = 0
    for a, b, c in terms:
        s ^= F.mul(F.mul(a, fr(b, i)), fr(c, j))
    return s


def kernel_basis(cols, n):
    """cols[k] = image of basis vector e_k (an n-bit int). Return basis of kernel as ints (bitmask of combination)."""
    # Gaussian elimination tracking combinations
    rows = [(cols[k], 1 << k) for k in range(n)]
    pivots = []  # (pivot_bit, value, combo)
    kernel = []
    for val, combo in rows:
        for pb, pv, pc in pivots:
            if (val >> pb) & 1:
                val ^= pv
                combo ^= pc
        if val == 0:
            kernel.append(combo)
        else:
            pivots.append((val.bit_length() - 1, val, combo))
    return kernel


_basis_cache = {}


def Lv_cols(F, i, j, v):
    """Columns L_v(e_k). L_v(w) = (v^(2^i)+v^(2^j)) w + (v+v^(2^j)) w^(2^i) + (v+v^(2^i)) w^(2^j)
    (expansion of T(1,v,w); cross-checked against T() in selftest)."""
    key = (F.n, F.m, i, j)
    if key not in _basis_cache:
        _basis_cache[key] = [(F.frob(1 << k, i), F.frob(1 << k, j)) for k in range(F.n)]
    vi, vj = F.frob(v, i), F.frob(v, j)
    c0, ci, cj = vi ^ vj, v ^ vj, v ^ vi
    cols = []
    for k, (ei, ej) in enumerate(_basis_cache[key]):
        cols.append(F.mul(c0, 1 << k) ^ F.mul(ci, ei) ^ F.mul(cj, ej))
    return cols


def selftest():
    rng = random.Random(1)
    for n in (6, 9, 13, 20):
        F = GF(n)
        for _ in range(20):
            i = rng.randrange(1, n - 1); j = rng.randrange(i + 1, n); v = rng.randrange(1 << n)
            assert Lv_cols(F, i, j, v) == [T(F, i, j, 1, v, 1 << k) for k in range(n)]
    print("selftest ok")


def rank_deficient_witness(F, i, j, v):
    """If dim ker L_v > 2 return w in ker \\ <1,v>, else None."""
    ker = kernel_basis(Lv_cols(F, i, j, v), F.n)
    if len(ker) <= 2:
        return None
    span = {0, 1, v, 1 ^ v}
    for k in ker:  # combos are already field elements (bit k = e_k = x^k)
        if k not in span:
            return k
    # dim ker >= 3 guarantees some basis vector outside a 2-dim subspace
    raise AssertionError


def candidates(F, rng, per_subfield=300, n_random=20000):
    """Elements of proper subfields F_{2^d} (d | n, 1 < d < n) first, then random elements."""
    n, N = F.n, (1 << F.n) - 1
    for d in range(2, n):
        if n % d:
            continue
        e = N // ((1 << d) - 1)
        for _ in range(64):  # find a generator-ish r of the subfield's multiplicative group (order (2^d-1))
            a, r, b, ee = rng.randrange(2, 1 << n), 1, None, e
            b = a
            while ee:
                if ee & 1:
                    r = F.mul(r, b)
                b = F.mul(b, b)
                ee >>= 1
            if r > 1:
                break
        x = r
        for _ in range(min((1 << d) - 2, per_subfield)):
            if x > 1:
                yield x
            x = F.mul(x, r)
    for _ in range(n_random):
        yield rng.randrange(2, 1 << n)


def equivalent_012(n, i1, i2):
    S = {0, i1, i2}
    for a in range(1, n):
        if gcd(a, n) != 1:
            continue
        for b in range(n):
            if {(a * x + b) % n for x in S} == {0, 1, 2}:
                return True
    return False


def canonical(n, i1, i2):
    best = None
    for a in range(1, n):
        if gcd(a, n) != 1:
            continue
        for b in range(n):
            s = tuple(sorted((a * x + b) % n for x in (0, i1, i2)))
            if len(set(s)) == 3 and s[0] == 0:
                best = s if best is None or s < best else best
    return best


def main():
    cmd = sys.argv[1]
    if cmd == "selftest":
        selftest()
    elif cmd == "count":
        n, i1, i2 = map(int, sys.argv[2:5])
        F = GF(n)
        c = 2
        for v in range(2, 1 << n):
            if len(kernel_basis(Lv_cols(F, i1, i2, v), n)) > 2:
                c += 1
        print(f"n={n} ({i1},{i2}) modulus={bin(F.m)} count={c}")
    elif cmd == "witnesses":
        N1, N2 = int(sys.argv[2]), int(sys.argv[3])
        out = open(sys.argv[4], "a") if len(sys.argv) > 4 else None
        rng = random.Random(12345)
        for n in range(N1, N2 + 1):
            F = GF(n)
            if os.environ.get("HZ_ALLPAIRS"):
                classes = [(0, i1, i2) for i1 in range(1, n) for i2 in range(i1 + 1, n)]
            else:
                classes = sorted({canonical(n, i1, i2) for i1 in range(1, n) for i2 in range(i1 + 1, n)})
            stuck = []
            for (_, i1, i2) in classes:
                if equivalent_012(n, i1, i2):
                    continue
                found = None
                for trial, v in enumerate(candidates(F, rng)):
                    w = rank_deficient_witness(F, i1, i2, v)
                    if w is not None:
                        found = (v, w, trial + 1)
                        break
                if found is None:
                    stuck.append((i1, i2))
                    print(f"n={n} ({i1},{i2}) NO WITNESS among subfield + 20000 random v  <-- candidate counterexample", flush=True)
                else:
                    line = f"{n} {F.m} {i1} {i2} 1 {found[0]} {found[1]}"
                    if out:
                        out.write(line + "\n")
                        out.flush()
            print(f"n={n} classes={len(classes)} non-equivalent-with-witness={len(classes) - len(stuck) - sum(equivalent_012(n, c[1], c[2]) for c in classes)} stuck={stuck}", flush=True)


if __name__ == "__main__":
    main()
