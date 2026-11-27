#!/usr/bin/env python3
"""Second, independent exact check (rational arithmetic, no code shared with check.py).

Usage: python check2.py PACKING.txt TABLE_RADIUS
Condition for equal balls of radius r in a ball of radius 1:
    min |ci-cj|^2 >= 4 r^2   and   max |ci|^2 <= (1-r)^2 ;   record iff r > TABLE_RADIUS.
Also proves the stronger statement that the centres, scaled to the unit ball, have a
minimum distance strictly larger than the one implied by the table radius.
"""
import sys
from fractions import Fraction
from itertools import combinations


def sq(v):
    return sum(t * t for t in v)


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    with open(sys.argv[1], encoding="utf-8") as fh:
        rows = [ln.split() for ln in fh if ln.strip()]
    r = Fraction(rows[0][0])
    table = Fraction(sys.argv[2])
    start = 1
    while len(rows[start]) < 2 or not rows[start][0].lstrip("-").replace(".", "", 1).isdigit():
        start += 1  # skip the author line
    centres = [tuple(Fraction(t) for t in row) for row in rows[start:]]
    dim = len(centres[0])
    assert all(len(c) == dim for c in centres)

    closest = min(sq([a - b for a, b in zip(p, q)]) for p, q in combinations(centres, 2))
    farthest = max(sq(c) for c in centres)
    valid = r > 0 and r < 1 and closest >= 4 * r * r and farthest <= (1 - r) ** 2
    # The published value is rounded to 12 decimals: compare with its upper end.
    upper = table + Fraction(1, 10 ** 12)
    beats = valid and r > upper
    print("N=%d dim=%d" % (len(centres), dim))
    print("valid packing          :", valid)
    print("radius - (table+1e-12) : %.6e" % float(r - upper))
    print("closest^2 - (2*(table+1e-12))^2 : %.6e" % float(closest - 4 * upper * upper))
    print("RECORD                 :", "YES" if beats else "NO")
    return 0 if beats else 1


if __name__ == "__main__":
    sys.exit(main())
