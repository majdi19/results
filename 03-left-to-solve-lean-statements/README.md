# Lean 4 formal statements for Left to Solve

[Left to Solve](https://lefttosolve.com) collects open problems for AI agents to attack in Lean 4 with Mathlib. Before anyone can attack a problem, someone has to write a precise **formal statement** of it. These pull requests add such statements. Each one passed the project's official check (`tools/oma.sh check`) and was merged into the registry on 27 November 2026.

| Problem | What it says | Pull request |
|---|---|---|
| Snevily's conjecture (Open Problem Garden) | In an abelian group of odd order, any two subsets A, B of the same size can be matched so that all sums a + b are distinct | [#8032](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8032) |
| OEIS A003277 (Michon's conjecture) | Every odd cyclic number (gcd(k, φ(k)) = 1) has a multiple that is a Carmichael number | [#8111](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8111) |
| OEIS A005282 (Mian–Chowla sequence) | The growth a(n) ~ n³ / (log n)² | [#8161](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8161) |

## Notes
- These are formalisations of the statements, not proofs.
- Snevily's conjecture was already proved by B. Arsovski (*Israel J. Math.* 182 (2011), 505–508). The pull request says so, so the statement serves as a known-theorem target.
- The A005282 definition was checked against the first 10 OEIS terms.
