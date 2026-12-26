# Result 20001675

## Arbitrary-Depth Exponential HOMFLY-PT Fibers over Quiver Point-Counting Polynomials of Plabic Links and Knots

**Status:** `independently_verified` (`publishable_theorem`, `novelty_status=verified_new`)<br>
**Resolved scope:** Explicit connected simple non-reduced plabic link and knot families of arbitrary jet depth r >= 1 where a single quiver point-counting and Alexander fiber contains 2^m distinct two-variable HOMFLY-PT polynomials<br>
**Field:** algebraic combinatorics, cluster algebras, and knot polynomials

## Summary

In connection with the Galashin--Lam problem on whether the recursive $\mathbb{F}_q$ quiver point-counting polynomial of a simple plabic graph determines the full two-variable HOMFLY-PT polynomial of its associated plabic link, we construct explicit infinite families of connected, simple, non-reduced plabic realizations of trees and corona-lifted trees of bounded degree. For every integer jet depth $r \ge 1$ and word length $m \ge 1$, we obtain $2^m$ connected simple plabic realizations on $N = 2n(r)m+8$ vertices ($n(r) \le 37r^2$) whose associated links are single-component knots sharing the same normalized quiver point-counting polynomial, the same Alexander specialization, the same first $r$ top-$a$ HOMFLY-PT layers, and all $a$-derivatives of order less than $r$ at $a=1$, while producing $2^m$ pairwise distinct two-variable HOMFLY-PT polynomials ($\log_2|\text{fiber}| \ge (N-8)/(74r^2)$).

## Open Boundaries

- Reduced simple plabic graphs and mutation-equivalence invariance of full two-variable HOMFLY-PT polynomials

## Reproduce

From the repository root, after `python -m pip install -r requirements.txt`:

```bash
python open-problems/20001675/knot_jet_fibers.py
```

It recomputes the whole certificate exactly and compares it with `knot_jet_fibers.json`, in about 30 seconds. Success is exit code 0 and `186 zero residuals; 24 exactly decoded words`. It checks explicit small cases; the statement for all `r` and `m` rests on the written proof.

## Files

| File | Purpose |
|---|---|
| `ARGUS_RESULT_20001675_TECHNICAL_REPORT.pdf` | Standalone technical report PDF |
| `ARGUS_RESULT_20001675_TECHNICAL_REPORT.tex` | LaTeX source for the technical report |
| `rooted_obstruction.md` | Mathematical proof / verification artifact |
| `exponential_fibers.md` | Mathematical proof / verification artifact |
| `scalar_fibers.md` | Mathematical proof / verification artifact |
| `full_jet_scalar_fibers.md` | Mathematical proof / verification artifact |
| `knot_jet_fibers.md` | Mathematical proof / verification artifact |
| `knot_jet_fibers.py` | Mathematical proof / verification artifact |
| `exponential_fibers.py`, `full_jet_scalar_fibers.py`, `jet_fibers.py`, `joint_refinement.py`, `plabic_realization.py`, `polarized_jet_fibers.py`, `refinement_obstruction.py`, `rooted_trees.py` | Helper functions used by the check, excerpted from the original project |
| `knot_jet_fibers.json` | Certificate the replay is compared with |
| `joint_certificate.json`, `scalar_fibers.json` | Input certificates from the earlier steps |
| `knot-jet-*.json` | Recorded input, contract, output and status of the determinant computation |
| `verification-summary.json` | Structured verification summary |
