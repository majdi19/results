# Hou–Zhao Conjecture 5.11: verified for all n ≤ 30, and for one exponent per class up to n = 64

**Majdi Shadi Khaleel** (ORCID 0009-0004-9802-3004) · 27 November 2026 · computational note (search code written with AI assistance; every claim is checked by certificates)

## Statement
X. Hou and S. Zhao, *Further Results on Sum-Freedom of Binary and q-ary Functions*, arXiv:2609.31489 (v2, 9 Oct 2026).
A function f: F_{2^n} → F_{2^n} is *3rd-order sum-free* if Σ_{x∈A} f(x) ≠ 0 for every 3-dimensional F_2-affine subspace A.
For 0 < i1 < i2 < n let f_{n,i1,i2}(X) = X^(1+2^i1+2^i2).

> **Conjecture 5.11.** f_{n,i1,i2} is 3rd-order sum-free on F_{2^n} iff {0,i1,i2} ~_n {0,1,2},
> where I ~_n J means aI + b = J (mod n) for some a, b with gcd(a,n) = 1.

The authors verified it for n ≤ 13. The "if" direction is a theorem: the class of {0,1,2} consists of the shifts of
{0,a,2a} with gcd(a,n) = 1, covered by their Corollary 2.8 together with invariance under x ↦ x². Conjecture 5.10
(the Welch case), which 5.11 implies, has since been proved (see Prior art).

## Result
1. **n ≤ 30, every exponent.** For each n with 5 ≤ n ≤ 30 and **every** pair 0 < i1 < i2 < n with {0,i1,i2} not ~_n {0,1,2}
   (3648 pairs), f_{n,i1,i2} is **not** 3rd-order sum-free. So Conjecture 5.11 holds for all n ≤ 30.
2. **31 ≤ n ≤ 64, one exponent per class.** For each 31 ≤ n ≤ 64 and one representative {0,i1,i2} of every ~_n class
   other than that of {0,1,2} (674 classes), f is not 3rd-order sum-free. This covers the other members of a class
   only if sum-freeness is invariant under ~_n. That is clear for translations (x ↦ x^2), but for multipliers
   a ≠ 1 the paper does not prove it (its Remark 2.9 concerns only the arithmetic-progression case). So for
   31 ≤ n ≤ 64 we claim the class representatives only; the full statement there is not yet verified.

No counterexample was found. Conjecture 5.11 is fully verified for n ≤ 30 (paper: n ≤ 13).

## Certificates
One line per case: `n m i1 i2 u v w`. Here m is an irreducible polynomial of degree n (integer, bit k = coefficient of x^k)
defining F_{2^n} = F_2[x]/(m), and u, v, w are field elements in the same encoding, linearly independent over F_2, with

  f(0)+f(u)+f(v)+f(w)+f(u+v)+f(u+w)+f(v+w)+f(u+v+w) = 0,

i.e. f sums to zero over the subspace ⟨u,v,w⟩. One such line proves that f is not 3rd-order sum-free.
Files: `certificates_all_pairs_n5-30.txt` (3648 lines) and `certificates_classes_n31-64.txt` (674 lines).

## How the certificates were found
f has algebraic degree 3, so its sum over a 3-flat y + ⟨u,v,w⟩ is a symmetric trilinear form T(u,v,w), independent of y.
By homogeneity we may take u = 1. Then L_v(w) = T(1,v,w) is F_2-linear in w and its kernel contains ⟨1,v⟩. So f is
sum-free iff dim ker L_v = 2 for all v ∉ F_2, and any w ∈ ker L_v \ ⟨1,v⟩ gives a certificate (1, v, w).
We tried v from proper subfields first (for classes like {0,1,n/2}, the useful v are rare among random elements),
then random v. L_v is the linear map whose Dickson matrix the paper uses. As a calibration, the number of v with
dim ker L_v ≥ 3 (plus 0 and 1) for the Welch exponent reproduces **every** entry of the paper's Table 1:
n = 5, 7, 9, 11, 13, 15 → 2, 44, 134, 464, 2186, 7988.

## How to check (seconds, no trust in the search code needed)
```
python check_certificates.py certificates_all_pairs_n5-30.txt --expect-all-pairs 5 30   # stdlib only, ~6 s
python check_certificates.py certificates_classes_n31-64.txt                            # stdlib only, ~2 s
python hz_verify.py certificates_all_pairs_n5-30.txt                                    # independent, uses sympy
```
`check_certificates.py` tests irreducibility of m (Rabin), linear independence, non-equivalence to {0,1,2}, and
evaluates the eight values x^d directly. `--expect-all-pairs` also checks that every non-equivalent pair is covered.
`hz_verify.py` is a second implementation sharing no code (sympy polynomials over GF(2)). Both accept all 4322 lines.

## Prior art (checked 27 November 2026)
- **Conjecture 5.10 (Welch) is proved:** D. Bhattacharjee, github.com/anaxia-research/eConjectureWelchSumFree (v1.0.0,
  9 Oct 2026; Zenodo 10.5281/zenodo.23553009), with an exact count via Kloosterman sums; and independently
  Cheng–Hu, *Counting subspaces with prescribed Welch sums*, arXiv:2610.15694 (11 Oct 2026).
- **Conjecture 5.11:** we found no proof, disproof or extended verification. We searched arXiv and the web, GitHub code
  (the only repositories citing arXiv:2609.31489 are the Welch proof above, citation indexes, and
  the-omega-institute/trureturing files on the paper's §4 questions), github.com/1337isnot1337/solved-conjectures and
  github.com/mrtea7300-netizen/resolved-open-conjectures. Heering–Kaspers–Taranchuk (arXiv:2605.22958) does not address it.
