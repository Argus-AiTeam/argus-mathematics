# Result 1275

## Essential-Spectrum Obstruction for Finite-Shift Dilation Restrictions in Hilbert-Polya Realizations

**Status:** `independently_verified` (`publishable_theorem`, `novelty_status=verified_new`)<br>
**Resolved scope:** For every nonzero complex polynomial P with P(1)=0 and no root in the open unit disk, every self-adjoint extension of the dilation generator restricted to P(S)C_c^infinity(0,infinity) has essential spectrum equal to R<br>
**Field:** spectral theory and analytic number theory

## Summary

A recurring approach to the Hilbert--P\'olya conjecture restricts the self-adjoint dilation generator $D = -i(x\frac{d}{dx}+\frac{1}{2})$ on $L^2((0,\infty),dx)$ to subspaces annihilating the trivial pole of the Riemann zeta function via shift operators $(S_a f)(x) = f(x-a)\mathbf{1}_{(a,\infty)}(x)$. We prove that for every nonzero complex polynomial $P(z)$ satisfying $P(1)=0$ and having no roots in the open unit disk $|z|<1$, the restriction of $D$ to the common dense domain $P(S)C_c^\infty(0,\infty)$ admits singular Weyl sequences at every real spectral parameter $\lambda \in \mathbb{R}$ with explicit residual decay $O(1/n)$. Consequently, every self-adjoint extension of this restriction—both in $L^2(0,\infty)$ and in the graph-norm completion $\|P(S)f\|_2$—has essential spectrum equal to the entire real line $\mathbb{R}$, ruling out a purely discrete zero-ordinate spectrum for this class of realizations.

## Open Boundaries

- General Hilbert-Polya spectral realizations and the Riemann Hypothesis

## Reproduce

From the repository root, after `python -m pip install -r requirements.txt`:

```bash
python open-problems/1275/check_finite_shift_certificate.py
```

It replays the exact algebra in about a second. Success is exit code 0 and `"status": "pass"`. The analytic part of the argument is in `finite_shift_obstruction.md` and is not checked by the script.

## Files

| File | Purpose |
|---|---|
| `ARGUS_RESULT_1275_TECHNICAL_REPORT.pdf` | Standalone technical report PDF |
| `ARGUS_RESULT_1275_TECHNICAL_REPORT.tex` | LaTeX source for the technical report |
| `finite_shift_obstruction.md` | Mathematical proof / verification artifact |
| `check_finite_shift_certificate.py` | Mathematical proof / verification artifact |
| `finite_shift_box_payload.json`, `finite_shift_box_output.json`, `finite_shift_box_process.json` | Recorded input, output and exit status of the interval computation |
| `verification-summary.json` | Structured verification summary |
