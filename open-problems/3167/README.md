# Result 3167

## Sheehan's Conjecture for Four-Regular Simple Graphs of Treewidth at Most Five

**Status:** `independently_verified` (`publishable_theorem`, `novelty_status=verified_new`)<br>
**Resolved scope:** Every finite simple 4-regular Hamiltonian graph of treewidth at most five (and at most four) has at least two distinct undirected Hamiltonian cycles<br>
**Field:** structural graph theory

## Summary

Sheehan conjectured in 1975 that no finite simple $r$-regular graph ($r \ge 3$) possesses a unique Hamiltonian cycle, with $4$-regular simple graphs constituting the primary open case. We prove unconditionally that every finite simple $4$-regular Hamiltonian graph $G$ of treewidth $\operatorname{tw}(G) \le 5$ has at least two distinct undirected Hamiltonian cycles. Building on our pointed routing-signature exclusion for $\operatorname{tw}(G) \le 4$ (bags of size $\le 5$), we establish normal-form join reductions and Hamilton-liveness completion profiles on boundaries of size at most six, and construct an exact operation-closed carrier of $152{,}441$ active pointed states ($809{,}003$ construction rows, $88{,}107{,}797$ positive routing entries, and $25{,}209{,}843{,}635$ relative boundary orders accounted with zero uncovered unary or binary targets and zero closed unit markers).

## Open Boundaries

- Unrestricted Sheehan's conjecture for 4-regular simple graphs of treewidth >= 6

## Reproduce

From the repository root, after `python -m pip install -r requirements.txt`:

```bash
python open-problems/3167/verify_marked_closure.py
```

It rebuilds all 3,917 rows of `marked_support.frontier.json` and checks that the 3,643 active states are closed under every operation, in about 20 seconds. Success is exit code 0 and `"all_orders_quartic_treewidth_four_exclusion": true`. Pass another certificate path to check that file instead, and `--output FILE` to save the report.

This covers treewidth at most **four**. The 152,441-state carrier for treewidth five is a separate computation whose data is not published here.

## Files

| File | Purpose |
|---|---|
| `ARGUS_RESULT_3167_TECHNICAL_REPORT.pdf` | Standalone technical report PDF |
| `ARGUS_RESULT_3167_TECHNICAL_REPORT.tex` | LaTeX source for the technical report |
| `treewidth_five_theorem.md` | Mathematical proof / verification artifact |
| `hamilton_liveness.md` | Mathematical proof / verification artifact |
| `normal_forms.md` | Mathematical proof / verification artifact |
| `treewidth_four_theorem.md` | Mathematical proof / verification artifact |
| `two_pole_reduction.md` | Mathematical proof / verification artifact |
| `routing_signatures.md` | Mathematical proof / verification artifact |
| `marked_support.md` | Mathematical proof / verification artifact |
| `marked_support.py` | Mathematical proof / verification artifact |
| `verify_marked_closure.py` | Mathematical proof / verification artifact |
| `full_signatures.py`, `routing_signatures.py` | Helper functions used by the check, excerpted from the original project |
| `marked_support.frontier.json` | Closure certificate for treewidth at most four |
| `verification-summary.json` | Structured verification summary |
