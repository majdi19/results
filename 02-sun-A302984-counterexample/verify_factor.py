"""Verifier 2 (number-theoretic criterion via sympy.factorint; written separately from verifier 1).

Usage: python verify_factor.py <mode> <n> [<n> ...]
Prints for each n whether it IS representable (any representation exists), and
for a non-representable n lists every offset with the obstructing prime of the remainder.

Criteria used:
  m = x^2 + y^2      <=> every prime p = 3 (mod 4) divides m to an even power   (m = 0 ok)
  m = x^2 + 2 y^2    <=> every prime p = 5,7 (mod 8) divides m to an even power (m = 0 ok)
  m = T_a + T_b      <=> 4m + 1 is a sum of two squares
  m = [y^2/3] + [z^2/4] (y,z>=1): no criterion; direct enumeration over y (values of [z^2/4] are k^2 or k^2+k)
"""
import sys
from math import isqrt
from sympy import factorint, binomial, bell


def two_sq(m):
    if m == 0:
        return True, None
    for p, e in factorint(m).items():
        if p % 4 == 3 and e % 2:
            return False, p
    return True, None


def x2_2y2(m):
    if m == 0:
        return True, None
    for p, e in factorint(m).items():
        if p % 8 in (5, 7) and e % 2:
            return False, p
    return True, None


def tri2(m):
    return two_sq(4 * m + 1)


def floor_form(m):
    # [z^2/4] takes exactly the values k^2 and k^2+k (k>=0); z>=1 gives 0 too (z=1).
    def quarter(t):
        if t < 0:
            return False
        k = isqrt(t)
        if k * k == t:
            return True
        k2 = isqrt(4 * t + 1)
        return k2 * k2 == 4 * t + 1
    y = 1
    while (y * y) // 3 <= m:
        if quarter(m - (y * y) // 3):
            return True, None
        y += 1
    return False, None


def offsets(mode, n):
    out = set()
    if mode in ("A302984", "A303637"):
        for z in range(0, n.bit_length() + 1):
            for w in range(0, n.bit_length() + 1):
                v = 2 ** z + 5 * 2 ** w
                if v <= n:
                    out.add(v)
    elif mode in ("A303540", "A303639"):
        sh = 0 if mode == "A303540" else 1
        vals, c = [], 0
        while binomial(2 * c + sh, c) <= n:
            vals.append(int(binomial(2 * c + sh, c)))
            c += 1
        for u in vals:
            for v in vals:
                if u + v <= n:
                    out.add(u + v)
    elif mode == "A303601":
        vals, k = [], 1
        while int(bell(k)) <= n:
            vals.append(int(bell(k)))
            k += 1
        for u in vals:
            for v in vals:
                if u + v <= n:
                    out.add(u + v)
    elif mode == "A343397":
        x = 1
        while 2 ** x <= n:
            out.add(2 ** x)
            x += 1
    return sorted(out)


TEST = {"A302984": x2_2y2, "A303637": two_sq, "A303540": two_sq, "A303639": two_sq,
        "A303601": tri2, "A343397": floor_form}


if __name__ == "__main__":
    mode = sys.argv[1]
    for s in sys.argv[2:]:
        n = int(s)
        offs = offsets(mode, n)
        witness, obstr = None, []
        for o in offs:
            ok, p = TEST[mode](n - o)
            if ok:
                witness = o
                break
            obstr.append((o, p))
        if witness is not None:
            print(f"{mode} n={n} REPRESENTABLE (offset {witness})")
        else:
            print(f"{mode} n={n} NOT REPRESENTABLE; checked {len(offs)} offsets")
            for o, p in obstr:
                print(f"   n-{o} = {n-o}  obstruction prime {p}")
