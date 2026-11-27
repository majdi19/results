"""Verifier 1 (brute force, integers only, independent of the search code).

Usage: python verify_brute.py <mode> <n> [<n> ...]
       python verify_brute.py <mode> --data K     (print a(1..K) counts, to compare with OEIS DATA)

For each n prints the number of representations a(n) exactly as OEIS defines it
(ordered constraints such as a<=b, c<=d respected), by direct enumeration.
Uses only math.isqrt; no factorisation.
"""
import sys
from math import isqrt, comb


def is_square(m):
    if m < 0:
        return False
    r = isqrt(m)
    return r * r == m


def bell_numbers(limit):
    # Bell triangle; returns Bell(k) for k = 0.. while <= limit
    out, row = [1], [1]
    while True:
        new = [row[-1]]
        for v in row:
            new.append(new[-1] + v)
        row = new
        if row[0] > limit:
            break
        out.append(row[0])
    return out  # out[k] = Bell(k)


def count_sq_plus(n, offsets, form):
    """Count (o, x, y) with n = o + Q(x, y). offsets: list of (value) with multiplicity."""
    total = 0
    for o in offsets:
        r = n - o
        if r < 0:
            continue
        total += count_form(r, form)
    return total


def count_form(r, form):
    c = 0
    if form == "x2+2y2":          # x, y >= 0
        y = 0
        while 2 * y * y <= r:
            if is_square(r - 2 * y * y):
                c += 1
            y += 1
    elif form == "x2+y2 x<=y":
        x = 0
        while 2 * x * x <= r:
            if is_square(r - x * x):
                c += 1
            x += 1
    elif form == "Ta+Tb a<=b":
        a = 0
        while 2 * (a * (a + 1) // 2) <= r:
            t = r - a * (a + 1) // 2
            # t = b(b+1)/2 <=> 8t+1 square
            if is_square(8 * t + 1):
                b = (isqrt(8 * t + 1) - 1) // 2
                if b >= a:
                    c += 1
            a += 1
    elif form == "[y2/3]+[z2/4] y,z>=1":
        y = 1
        while y * y // 3 <= r:
            t = r - y * y // 3
            # count z >= 1 with z^2 // 4 == t
            z0 = isqrt(4 * t)
            for z in (z0 - 1, z0, z0 + 1, z0 + 2):
                if z >= 1 and z * z // 4 == t:
                    c += 1
            y += 1
    else:
        raise ValueError(form)
    return c


def offsets_for(mode, n):
    if mode in ("A302984", "A303637"):
        offs = []
        z = 0
        while 2 ** z <= n:
            w = 0
            while 2 ** z + 5 * 2 ** w <= n:
                offs.append(2 ** z + 5 * 2 ** w)
                w += 1
            z += 1
        return offs
    if mode in ("A303540", "A303639"):
        if mode == "A303540":
            cb = lambda c: comb(2 * c, c)
        else:
            cb = lambda c: comb(2 * c + 1, c)
        vals = []
        c = 0
        while cb(c) <= n:
            vals.append(cb(c))
            c += 1
        return [vals[i] + vals[j] for i in range(len(vals)) for j in range(i, len(vals)) if vals[i] + vals[j] <= n]
    if mode == "A303601":
        B = bell_numbers(n)
        ks = list(range(1, len(B)))   # 0 < k <= m
        return [B[k] + B[m] for k in ks for m in ks if k <= m and B[k] + B[m] <= n]
    if mode == "A343397":
        offs = []
        x = 1
        while 2 ** x <= n:
            offs.append(2 ** x)
            x += 1
        return offs
    raise ValueError(mode)


FORM = {"A302984": "x2+2y2", "A303637": "x2+y2 x<=y", "A303540": "x2+y2 x<=y",
        "A303639": "x2+y2 x<=y", "A303601": "Ta+Tb a<=b", "A343397": "[y2/3]+[z2/4] y,z>=1"}


def a(mode, n):
    return count_sq_plus(n, offsets_for(mode, n), FORM[mode])


if __name__ == "__main__":
    mode = sys.argv[1]
    if sys.argv[2] == "--data":
        K = int(sys.argv[3])
        print(", ".join(str(a(mode, n)) for n in range(1, K + 1)))
    else:
        for s in sys.argv[2:]:
            n = int(s)
            print(f"{mode} n={n} a(n)={a(mode, n)}")
