# Counterexample to Zhi-Wei Sun's conjecture in OEIS A302984

**Conjecture** ([A302984](https://oeis.org/A302984), Sun 2018; verified there for n ≤ 10^9): every n > 5 can be written as

    n = x^2 + 2y^2 + 2^z + 5*2^w,   x, y, z, w nonnegative integers.

**Result.** n = **4375339279** has no such representation. It is the smallest counterexample. Up to 78,936,801,280 there are exactly 15 counterexamples, listed in `counterexamples_upto_7.89e10.txt`. All of them are ≡ 79 (mod 80).

> **Priority.** The same smallest counterexample and the same list were posted one day earlier, on 26 Nov 2026, in [joeyhlu/sun-representation-counterexamples](https://github.com/joeyhlu/sun-representation-counterexamples), with a Lean proof. Our search (27 Nov 2026) was independent, and our list agrees with theirs exactly. That is an independent confirmation, but priority belongs to that earlier report.

## Why it holds (certificate)
A positive integer m is of the form x^2 + 2y^2 exactly when every prime p ≡ 5 or 7 (mod 8) divides m to an even power (see D. A. Cox, *Primes of the Form x² + ny²*). There are 955 distinct values o = 2^z + 5·2^w ≤ n, and n itself is not one of them. For each o, `A302984_certificate.txt` gives a prime p ≡ 5 or 7 (mod 8) that divides n − o to an odd power. For example:
- n − 6 is divisible by 263 exactly once;
- n − 7 is divisible by 29 exactly once.

## Verify (three independent checks)
    python check_certificate.py A302984_certificate.txt      # stdlib, ~1 s
    python verify_brute.py A302984 4375339279                # direct enumeration, no factoring, ~20 s
    python verify_factor.py A302984 4375339279               # criterion with full factorisation (needs sympy)

A fourth independent brute-force check also reproduces the first 60 published terms of A302984.

Archive: [doi.org/10.5281/zenodo.24599782](https://doi.org/10.5281/zenodo.24599782)
