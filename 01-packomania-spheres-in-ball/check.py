#!/usr/bin/env python3
"""Exact, standalone checker for packings of N equal balls in a ball of radius 1.

Standard library only; integer arithmetic only (no floats, no tolerance).

File format (Packomania style):
    line 1: radius r of the small balls (decimal string)
    line 2: author name(s)
    line 3+: one centre per line, `dim` decimal coordinates

Accepted iff  |c_i - c_j|^2 >= (2r)^2  for all i<j  and  |c_i|^2 <= (1-r)^2.

Usage: python check.py FILE [--dim 5] [--n N] [--record R]
  --record R : published radius (as printed on the table); the file passes the
               "improvement" test only if r > R + 1e-12.
"""
import argparse
import hashlib
import sys
from decimal import Decimal

SCALE_DIGITS = 40
SCALE = 10 ** SCALE_DIGITS


def to_int(text):
    sign, digits, exp = Decimal(text).as_tuple()
    if not isinstance(exp, int):
        raise ValueError("not a finite number: " + text)
    value = int("".join(map(str, digits)))
    shift = exp + SCALE_DIGITS
    if shift < 0:
        if value % 10 ** (-shift):
            raise ValueError("more than %d decimals: %s" % (SCALE_DIGITS, text))
        value //= 10 ** (-shift)
    else:
        value *= 10 ** shift
    return -value if sign else value


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--dim", type=int, default=5)
    ap.add_argument("--n", type=int)
    ap.add_argument("--record")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    raw = open(a.file, "rb").read()
    lines = [s.strip() for s in raw.decode("utf-8").splitlines() if s.strip()]
    r_text = lines[0]
    r = to_int(r_text)
    pts = []
    for line in lines[2:]:
        f = line.split()
        if len(f) != a.dim:
            sys.exit("FAIL: expected %d coordinates, got %d" % (a.dim, len(f)))
        pts.append([to_int(v) for v in f])
    n = len(pts)
    if a.n is not None and n != a.n:
        sys.exit("FAIL: expected N=%d, file has %d" % (a.n, n))
    if not 0 < r < SCALE:
        sys.exit("FAIL: radius out of range")

    need = 4 * r * r
    room = (SCALE - r) ** 2
    bad_pairs = 0
    bad_wall = 0
    min_pair = None
    max_norm = 0
    for i, p in enumerate(pts):
        s = sum(x * x for x in p)
        max_norm = max(max_norm, s)
        if s > room:
            bad_wall += 1
        for q in pts[i + 1:]:
            d = sum((x - y) * (x - y) for x, y in zip(p, q))
            if d < need:
                bad_pairs += 1
            if min_pair is None or d < min_pair:
                min_pair = d

    ok = bad_pairs == 0 and bad_wall == 0
    print("file      :", a.file)
    print("sha256    :", hashlib.sha256(raw).hexdigest())
    print("dim, N    :", a.dim, n)
    print("radius    :", r_text)
    print("pairs     :", n * (n - 1) // 2, "checked, overlapping:", bad_pairs)
    print("container :", n, "checked, outside:", bad_wall)
    print("slack     : min_dist^2-(2r)^2 = %.3e ; (1-r)^2-max_norm^2 = %.3e"
          % (((min_pair or need) - need) / SCALE ** 2, (room - max_norm) / SCALE ** 2))
    print("VALID     :", "YES" if ok else "NO")
    if a.record:
        gain = r - to_int(a.record)
        better = ok and gain > to_int("1e-12")
        print("record    :", a.record)
        print("gain      : %+.6e" % (gain / SCALE))
        print("IMPROVES  :", "YES" if better else "NO")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
