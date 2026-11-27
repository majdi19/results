#!/usr/bin/env python3
"""Exact checker for a spherical code (standard library only, integer arithmetic).

File: one point per line, coordinates separated by commas (the upload format of
spherical-codes.org). Points need not be normalised: the angle between x and y is
decided exactly by  cos <= t  <=>  <x,y> <= 0  or  <x,y>^2 <= t^2 |x|^2 |y|^2   (t >= 0).

The table prints cosines rounded UP to 12 decimals, and a code is accepted only if
its rounded value is smaller. So the test here is  max cos <= TABLE - 1e-12.
It is run twice: on the decimals as written, and on the nearest doubles (the site
stores doubles), the second time with an extra safety margin of 2e-13.

Usage: python sc_check.py FILE TABLE_COS [--dim D] [--n N]
Exit 0 only if both tests pass.
"""
import argparse
import hashlib
import sys
from fractions import Fraction


def integers(rows):
    """Scale every coordinate by one common factor so that all are integers."""
    den = 1
    for row in rows:
        for v in row:
            q = v.denominator
            if den % q:
                a, b = den, q
                while b:
                    a, b = b, a % b
                den = den // a * q
    return [[v.numerator * (den // v.denominator) for v in row] for row in rows]


def worst_ok(pts, t):
    """True iff every pair has cos <= t (t a non-negative Fraction); also returns max cos^2 for info."""
    norms = [sum(x * x for x in p) for p in pts]
    if min(norms) == 0:
        return False, None
    num, den = t.numerator ** 2, t.denominator ** 2
    bad = 0
    best = (0, 1)
    for i, p in enumerate(pts):
        for j in range(i + 1, len(pts)):
            s = sum(x * y for x, y in zip(p, pts[j]))
            if s <= 0:
                continue
            a, b = s * s, norms[i] * norms[j]
            if a * den > num * b:
                bad += 1
            if a * best[1] > best[0] * b:
                best = (a, b)
    return bad == 0, (best[0] / best[1]) ** 0.5


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("table_cos")
    ap.add_argument("--dim", type=int)
    ap.add_argument("--n", type=int)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    raw = open(a.file, "rb").read()
    text = [[v.strip() for v in line.strip().rstrip(",").split(",")]
            for line in raw.decode("utf-8").splitlines() if line.strip()]
    dim, n = len(text[0]), len(text)
    if any(len(r) != dim for r in text) or (a.dim and dim != a.dim) or (a.n and n != a.n):
        sys.exit("FAIL: wrong shape")
    t = Fraction(a.table_cos) - Fraction(1, 10 ** 12)
    if t < 0:
        sys.exit("FAIL: this checker needs a positive table cosine")
    ok1, c1 = worst_ok(integers([[Fraction(v) for v in r] for r in text]), t)
    ok2, c2 = worst_ok(integers([[Fraction(float(v)) for v in r] for r in text]), t - Fraction(2, 10 ** 13))
    print("file      :", a.file)
    print("sha256    :", hashlib.sha256(raw).hexdigest())
    print("dim, N    :", dim, n)
    print("table cos :", a.table_cos)
    print("our max cos (approx, decimals / doubles): %.15f / %.15f" % (c1, c2))
    print("exact, as written       :", "YES" if ok1 else "NO")
    print("exact, doubles + margin :", "YES" if ok2 else "NO")
    print("IMPROVES  :", "YES" if ok1 and ok2 else "NO")
    sys.exit(0 if ok1 and ok2 else 1)


if __name__ == "__main__":
    main()
