# P vs NP: an honest attempt

These notes push twelve known lines of attack on P vs NP as far as they go,
and mark exactly where each one breaks. **They do not resolve the problem.**
Every claim is labeled as proven (with a citation or an exact computation)
or as the point where the argument fails.

- [Round 1](p-vs-np-attempt.md): counting and diagonalization, random
  restrictions, gate elimination, the algorithmic method, and fast SAT
  solvers.
- [Round 2](p-vs-np-attempt-round-2.md): exact computation, monotone
  circuits, formulas and KRW, algebraic complexity and GCT, hardness
  magnification, independence, and linear-programming formulations.

## Experiments

All are plain Python 3 with no dependencies.

| Script | What it shows |
|---|---|
| `experiments/php_dpll.py` | DPLL needs exactly 2·n! − 1 search nodes on the pigeonhole formulas, factorial growth that Haken's theorem says no resolution-based solver can avoid |
| `experiments/exact_circuit_size.py` | The exact minimum circuit size of all 256 Boolean functions on 3 inputs (the hardest need 4 gates) |

Run the checks behind the numbers quoted in the docs:

```
python3 -m unittest discover experiments
```
