"""Standalone certificate checker for A302984 counterexample (no third-party libraries).

Claim: n = 4375339279 is NOT of the form x^2 + 2y^2 + 2^z + 5*2^w (x,y,z,w >= 0 integers).

Certificate: for every offset o = 2^z + 5*2^w <= n, a prime p with p = 5 or 7 (mod 8)
dividing m = n - o to an ODD power. By the classical theorem (Fermat/Euler/Lagrange),
m > 0 is of the form x^2 + 2y^2 iff every prime p = 5,7 (mod 8) divides m to an even power,
so each such m is not of that form. m = 0 cannot occur because n itself is not of the form 2^z + 5*2^w (checked below).

Usage: python check_certificate.py certificate.txt
Certificate lines: "<offset> <prime>"
"""
import sys


def is_prime(p):
    if p < 2:
        return False
    i = 2
    while i * i <= p:
        if p % i == 0:
            return False
        i += 1
    return True


def main(path):
    n = 4375339279
    cert = {}
    with open(path) as f:
        for line in f:
            if line.strip() and not line.startswith("#"):
                o, p = map(int, line.split())
                cert[o] = p
    offsets = set()
    z = 0
    while 2 ** z <= n:
        w = 0
        while 2 ** z + 5 * 2 ** w <= n:
            offsets.add(2 ** z + 5 * 2 ** w)
            w += 1
        z += 1
    assert set(cert) == offsets, "certificate must cover exactly the offsets <= n"
    for o, p in cert.items():
        m = n - o
        assert m > 0
        assert p % 8 in (5, 7) and is_prime(p), (o, p)
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        assert e % 2 == 1, (o, p, e)
    print(f"OK: all {len(offsets)} offsets obstructed; n = {n} is a counterexample to A302984.")


if __name__ == "__main__":
    main(sys.argv[1])
