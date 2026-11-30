# 367 improved packings of equal spheres in 5- and 6-dimensional balls

**Claim.** For 249 values of N in dimension 5 (N = 163–430) and 80 values in dimension 6 (N = 51–259), we give N non-overlapping equal spheres inside the unit ball with a larger radius than the [Packomania](http://hydra.nat.uni-magdeburg.de/packing/) tables (hsp5, hsp6; last updated 09-Nov-2026). The largest relative gain is +0.53% (dimension 6).

**Update, 30 Nov 2026 (batch 2).** 26 more values of N in dimension 5 (N = 408–414, 432–441, 443–447, 449–452) and 12 in dimension 6 (N = 93, 95, 97, 98, 101, 102, 104, 107–109, 116, 125), compared with the live tables on that day. Totals: 275 in dimension 5 and 92 in dimension 6, 367 in all.

**Archive:** [10.5281/zenodo.24679086](https://doi.org/10.5281/zenodo.24679086) (version 2; version 1 is 10.5281/zenodo.24593776). Batch 1 was emailed to the Packomania maintainer on 27 Nov 2026 and batch 2 on 30 Nov 2026; neither has been reviewed or accepted yet.

## Files
- `hsp5_submission.zip`, `hsp6_submission.zip`: one `hspD_N.pck` per packing.
  - Line 1: the sphere radius r (container radius 1, centred at the origin).
  - Line 2: the author.
  - Then N lines of D coordinates.
- `hsp5_submission_batch2.zip`, `hsp6_submission_batch2.zip`: batch 2, same format; `summary_hsp5_batch2.csv`, `summary_hsp6_batch2.csv`: its summaries.
- `summary_hsp5.csv`, `summary_hsp6.csv`: N, table radius, new radius, and the absolute and relative gain.
- `check.py` (integer arithmetic) and `check2.py` (rational arithmetic): two independent exact checkers.
- `SHA256SUMS`

## Verify
    unzip hsp5_submission.zip hsp5_163.pck
    python check2.py hsp5_163.pck 0.262299679314
    python check.py hsp5_163.pck --dim 5 --n 163 --record 0.262299679314

A packing is valid when every pair of centres is at least 2r apart and every centre is within 1 − r of the origin.

## Method and scope
- **Method:** a GPU search that perturbs published configurations for N−1, N and N+1, relaxes them, and polishes the result with linear programming.
- **Scope:** these are best-known packings, not optimality proofs. In dimension 6, 9 values (N = 179, 180, 200–202, 211–214) can be reached trivially by deleting spheres from a larger-N table packing, so they are not claimed as new configurations.
