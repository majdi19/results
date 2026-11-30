# Spherical codes with smaller maximal cosine than Cohn's table (MIT)

Point sets on the unit sphere whose largest pairwise cosine is smaller than the value in Henry Cohn's [table of spherical codes](https://spherical-codes.org/) at the time of checking. A smaller cosine means a larger minimal angle, which is better.

## Batches 1-3, uploaded 27-28 Nov 2026: 21 codes, all accepted by its automatic check

On 30 Nov 2026 eight of them were still the current entries, credited to Majdi Shadi Khaleel (marked *current*). The other 13 have been improved since by Vadim Borisov (9) and Henry Cohn (4).

| Dimension | Points | Table value before | Our cosine | File | 30 Nov |
|---|---|---|---|---|---|
| 5 | 83 | 0.655397827372 | 0.655372639625 | `sc_5_83.txt` | improved since |
| 7 | 149 | 0.545142868696 | 0.545040708745 | `sc_7_149.txt` | current |
| 7 | 157 | 0.556018844774 | 0.555975127318 | `sc_7_157.txt` | current |
| 11 | 159 | 0.366462920891 | 0.366453549016 | `sc_11_159.txt` | improved since |
| 12 | 114 | 0.290213511807 | 0.288743594538 | `batch2/sc_12_114.txt` | improved since |
| 7 | 99 | 0.492866004641 | 0.492744940542 | `batch2/sc_7_99.txt` | improved since |
| 11 | 93 | 0.281321792363 | 0.281321658246 | `batch2/sc_11_93.txt` | improved since |
| 10 | 197 | 0.439839307762 | 0.439717433938 | `batch2/sc_10_197.txt` | improved since |
| 8 | 144 | 0.480735723918 | 0.480459154848 | `batch2/sc_8_144.txt` | improved since |
| 10 | 180 | 0.424012889902 | 0.422502948838 | `batch2/sc_10_180.txt` | improved since |
| 9 | 110 | 0.404774422569 | 0.403838390917 | `batch2/sc_9_110.txt` | current |
| 13 | 70 | 0.201189045630 | 0.200000000000 | `batch3/sc_13_70.txt` | current |
| 6 | 149 | 0.644456186062 | 0.643732520814 | `batch3/sc_6_149.txt` | improved since |
| 6 | 139 | 0.635634211601 | 0.634965245348 | `batch3/sc_6_139.txt` | improved since |
| 8 | 91 | 0.422009108844 | 0.421634310728 | `batch3/sc_8_91.txt` | improved since |
| 6 | 116 | 0.596346045919 | 0.595883893575 | `batch3/sc_6_116.txt` | current |
| 11 | 48 | 0.194692361538 | 0.194576337733 | `batch3/sc_11_48.txt` | current |
| 8 | 50 | 0.313742364494 | 0.313576912838 | `batch3/sc_8_50.txt` | current |
| 7 | 93 | 0.481351997373 | 0.481192048642 | `batch3/sc_7_93.txt` | improved since |
| 11 | 102 | 0.304425459275 | 0.304330875661 | `batch3/sc_11_102.txt` | improved since |
| 9 | 107 | 0.397603760842 | 0.397497630463 | `batch3/sc_9_107.txt` | current |

## Batch 4, uploaded 30 Nov 2026: 54 further codes

The table's automatic check accepted all 54 ("54 accepted, 0 not improving, 0 invalid, 0 errors"); attribution is awaiting the maintainers' review.

Checked on 30 Nov 2026 against the live table, in exact integer arithmetic, by two separate programs. Relative improvement at least 1e-6. Found 28-29 Nov 2026.

The data of Vahteristo (arXiv 2610.19988), Volkopat/Spherical-Codes-Records and elder-plinius/V3R1T4S (pull request titles) had no value at least this good for these pairs.

| Dimension | Points | Live table value (holder) | Our cosine | Relative gain | File |
|---|---|---|---|---|---|
| 5 | 91 | 0.670415108805 (Sloane et al) | 0.670349683067 | 9.8e-05 | `batch4/sc_5_91.txt` |
| 5 | 117 | 0.706814692622 (Vadim Borisov, 2026) | 0.706653442304 | 2.3e-04 | `batch4/sc_5_117.txt` |
| 5 | 134 | 0.726093253077 (Antoine Jay, 2026) | 0.725966863267 | 1.7e-04 | `batch4/sc_5_134.txt` |
| 5 | 135 | 0.726910833053 (Vadim Borisov, 2026) | 0.726870192011 | 5.6e-05 | `batch4/sc_5_135.txt` |
| 5 | 145 | 0.735453392058 (Antoine Jay, 2026) | 0.735338915202 | 1.6e-04 | `batch4/sc_5_145.txt` |
| 5 | 164 | 0.750864670567 (Vadim Borisov, 2026) | 0.750833867128 | 4.1e-05 | `batch4/sc_5_164.txt` |
| 5 | 166 | 0.752533065467 (Vadim Borisov, 2026) | 0.752320033470 | 2.8e-04 | `batch4/sc_5_166.txt` |
| 5 | 167 | 0.752831781155 (Vadim Borisov, 2026) | 0.752815451872 | 2.2e-05 | `batch4/sc_5_167.txt` |
| 5 | 181 | 0.763792259706 (Antoine Jay, 2026) | 0.763653158150 | 1.8e-04 | `batch4/sc_5_181.txt` |
| 5 | 191 | 0.767816962517 (Antoine Jay, 2026) | 0.767791999564 | 3.3e-05 | `batch4/sc_5_191.txt` |
| 5 | 193 | 0.769633176556 (Vadim Borisov, 2026) | 0.769613844622 | 2.5e-05 | `batch4/sc_5_193.txt` |
| 6 | 127 | 0.615810883494 (Antoine Jay, 2026) | 0.615808954270 | 3.1e-06 | `batch4/sc_6_127.txt` |
| 6 | 128 | 0.617722350941 (Antoine Jay, 2026) | 0.617626975430 | 1.5e-04 | `batch4/sc_6_128.txt` |
| 6 | 138 | 0.633516264973 (Vadim Borisov, 2026) | 0.633410338201 | 1.7e-04 | `batch4/sc_6_138.txt` |
| 6 | 140 | 0.636245878432 (Antoine Jay, 2026) | 0.636068934833 | 2.8e-04 | `batch4/sc_6_140.txt` |
| 6 | 150 | 0.644665562779 (Vadim Borisov, 2026) | 0.644521275744 | 2.2e-04 | `batch4/sc_6_150.txt` |
| 6 | 158 | 0.649811587096 (Antoine Jay, 2026) | 0.649465989728 | 5.3e-04 | `batch4/sc_6_158.txt` |
| 6 | 169 | 0.658660237462 (Vadim Borisov, 2026) | 0.658581707799 | 1.2e-04 | `batch4/sc_6_169.txt` |
| 6 | 171 | 0.661210547554 (Vadim Borisov, 2026) | 0.661208504309 | 3.1e-06 | `batch4/sc_6_171.txt` |
| 6 | 177 | 0.667240666960 (Antoine Jay, 2026) | 0.667238314966 | 3.5e-06 | `batch4/sc_6_177.txt` |
| 6 | 178 | 0.668346473583 (Antoine Jay, 2026) | 0.668315039006 | 4.7e-05 | `batch4/sc_6_178.txt` |
| 6 | 180 | 0.670165942659 (Antoine Jay, 2026) | 0.669733883712 | 6.4e-04 | `batch4/sc_6_180.txt` |
| 6 | 182 | 0.671571504684 (Antoine Jay, 2026) | 0.670909143136 | 9.9e-04 | `batch4/sc_6_182.txt` |
| 6 | 195 | 0.675960595021 (Antoine Jay, 2026) | 0.675954857951 | 8.5e-06 | `batch4/sc_6_195.txt` |
| 6 | 202 | 0.681940823989 (Vadim Borisov, 2026) | 0.681595518457 | 5.1e-04 | `batch4/sc_6_202.txt` |
| 7 | 92 | 0.479765789342 (Henry Cohn, 2026) | 0.479575085995 | 4.0e-04 | `batch4/sc_7_92.txt` |
| 7 | 100 | 0.493822334315 (Vadim Borisov, 2026) | 0.493660963606 | 3.3e-04 | `batch4/sc_7_100.txt` |
| 8 | 97 | 0.427493089847 (Antoine Jay, 2026) | 0.427486480866 | 1.5e-05 | `batch4/sc_8_97.txt` |
| 8 | 123 | 0.461840702781 (Antoine Jay, 2026) | 0.461651285151 | 4.1e-04 | `batch4/sc_8_123.txt` |
| 9 | 111 | 0.405551585113 (Vadim Borisov, 2026) | 0.405547803592 | 9.3e-06 | `batch4/sc_9_111.txt` |
| 9 | 113 | 0.408162686030 (Vadim Borisov, 2026) | 0.407877190382 | 7.0e-04 | `batch4/sc_9_113.txt` |
| 10 | 85 | 0.314374438140 (Henry Cohn, 2026) | 0.314031634505 | 1.1e-03 | `batch4/sc_10_85.txt` |
| 10 | 89 | 0.322506784130 (Vadim Borisov, 2026) | 0.322240888091 | 8.2e-04 | `batch4/sc_10_89.txt` |
| 10 | 117 | 0.358007194180 (Vadim Borisov, 2026) | 0.357993169400 | 3.9e-05 | `batch4/sc_10_117.txt` |
| 10 | 248 | 0.463975046671 (Vadim Borisov, 2026) | 0.463663390120 | 6.7e-04 | `batch4/sc_10_248.txt` |
| 11 | 72 | 0.252494376348 (Vadim Borisov, 2026) | 0.252446542711 | 1.9e-04 | `batch4/sc_11_72.txt` |
| 11 | 110 | 0.320975522475 (Vadim Borisov, 2026) | 0.320943422566 | 1.0e-04 | `batch4/sc_11_110.txt` |
| 11 | 187 | 0.394530447282 (Vadim Borisov, 2026) | 0.393852247295 | 1.7e-03 | `batch4/sc_11_187.txt` |
| 11 | 217 | 0.411678104966 (Vadim Borisov, 2026) | 0.411651258981 | 6.5e-05 | `batch4/sc_11_217.txt` |
| 11 | 231 | 0.424742901183 (Vadim Borisov, 2026) | 0.424519407746 | 5.3e-04 | `batch4/sc_11_231.txt` |
| 12 | 69 | 0.225086848572 (Henry Cohn, 2026) | 0.224935418952 | 6.7e-04 | `batch4/sc_12_69.txt` |
| 12 | 115 | 0.291518718165 (Vadim Borisov, 2026) | 0.291480276628 | 1.3e-04 | `batch4/sc_12_115.txt` |
| 12 | 182 | 0.345407973691 (Vadim Borisov, 2026) | 0.344965055310 | 1.3e-03 | `batch4/sc_12_182.txt` |
| 12 | 233 | 0.390780281153 (Vadim Borisov, 2026) | 0.389605667870 | 3.0e-03 | `batch4/sc_12_233.txt` |
| 12 | 293 | 0.408649800599 (Vadim Borisov, 2026) | 0.408589311493 | 1.5e-04 | `batch4/sc_12_293.txt` |
| 13 | 118 | 0.268674625218 (Vadim Borisov, 2026) | 0.268624628417 | 1.9e-04 | `batch4/sc_13_118.txt` |
| 13 | 120 | 0.270653641253 (Vadim Borisov, 2026) | 0.270620068567 | 1.2e-04 | `batch4/sc_13_120.txt` |
| 13 | 179 | 0.307392457213 (Vadim Borisov, 2026) | 0.306656948670 | 2.4e-03 | `batch4/sc_13_179.txt` |
| 14 | 139 | 0.268332914686 (Vadim Borisov, 2026) | 0.268324127852 | 3.3e-05 | `batch4/sc_14_139.txt` |
| 15 | 43 | 0.099863843733 (Henry Cohn, 2025) | 0.099681226489 | 1.8e-03 | `batch4/sc_15_43.txt` |
| 15 | 145 | 0.237064197363 (Vadim Borisov, 2026) | 0.236607360306 | 1.9e-03 | `batch4/sc_15_145.txt` |
| 15 | 250 | 0.294408402260 (Vadim Borisov, 2026) | 0.294407044005 | 4.6e-06 | `batch4/sc_15_250.txt` |
| 16 | 77 | 0.156163100882 (Vadim Borisov, 2026) | 0.156162234653 | 5.5e-06 | `batch4/sc_16_77.txt` |
| 16 | 109 | 0.191421856755 (Vadim Borisov, 2026) | 0.191416545306 | 2.8e-05 | `batch4/sc_16_109.txt` |

## Files and verification
- One point per line, coordinates separated by commas. Points are not necessarily normalised; the checker normalises them.
- `sc_check.py`: exact checker (standard library). It verifies that every pairwise cosine is below the given table value, for example:

      python sc_check.py batch4/sc_12_233.txt 0.390780281153 --dim 12 --n 233

- `SHA256SUMS`

## Method and scope
- A GPU search seeded from codes already in the table, followed by local optimisation of the maximal inner product. The code was developed with the help of AI coding agents (Claude, Anthropic).
- Best-known codes, not optimality proofs. Cosines above are printed truncated to 12 decimals; the files and the checker are authoritative. The table changes daily, so any entry may have been improved since.
