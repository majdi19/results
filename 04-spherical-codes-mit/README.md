# Four improved spherical codes (Cohn's table of spherical codes)

**Claim.** For four (dimension, number of points) pairs, we give point sets on the unit sphere whose largest pairwise cosine is smaller than in Henry Cohn's [table of spherical codes](https://spherical-codes.org/) (MIT) as of 27 Nov 2026. A smaller cosine means a larger minimal angle, which is better.

| Dimension | Points | Previous cosine (holder) | New cosine | File |
|---|---|---|---|---|
| 5 | 83 | 0.655397827372 (Henry Cohn, 2026) | 0.655372639625 | `sc_5_83.txt` |
| 7 | 149 | 0.545142868696 (Vadim Borisov, 2026) | 0.545040708745 | `sc_7_149.txt` |
| 7 | 157 | 0.556018844774 (Antoine Jay, 2026) | 0.555975127318 | `sc_7_157.txt` |
| 11 | 159 | 0.366462920891 (Vadim Borisov, 2026) | 0.366453549016 | `sc_11_159.txt` |

**Status.** Uploaded to spherical-codes.org on 27 Nov 2026. The site's automatic check accepted all 4 codes ("4 accepted, 0 not improving, 0 invalid"); attribution is awaiting the maintainers' review.

**Priority check (before upload):**
- the live table rows;
- the data of Vahteristo, arXiv 2610.19988 (Zenodo 10.5281/zenodo.23270586);
- github.com/Volkopat/Spherical-Codes-Records;
- github.com/elder-plinius/V3R1T4S.

None of them had values at least this good for these four pairs.

## Files and verification
- Each file is one point per line, with coordinates separated by commas. The points are not necessarily normalised; the checker normalises them.
- `sc_check.py`: an exact checker. It verifies, in exact rational arithmetic on the written decimals, that every pairwise cosine is below the given table value.

      python sc_check.py sc_7_149.txt 0.545142868696 --dim 7 --n 149

- `SHA256SUMS`

## Method
- A GPU search seeded from codes already in the table, followed by local optimisation of the maximal inner product.
- These are best-known codes, not optimality proofs.
