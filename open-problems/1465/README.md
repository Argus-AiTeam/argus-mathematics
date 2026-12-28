# Result 1465

## A closed-piece obstruction for the regular parameter locus of Fu 2026

**Status:** independently_verified for the closed-piece obstruction (Lean logical core checked)<br>
**Resolved scope:** For P(x)=x^2, the identity regular-parameter slice is punctured and rules out an ambient-locally-finite closed-piece cover (Lean logical core checked)<br>
**Field:** model theory, o-minimal structures, and real analytic geometry

For the allowed system $n=1, k=u=0, P(x,l_1,l_2,\epsilon,\delta)=x^2$ in Fu (2026, `arXiv:2604.03477v2`), the identity-coordinate regular-parameter slice in $[-1,1]$ is

$$
[-1,1] \setminus \{0\}.
$$

Because this slice is not closed in $[-1,1]$, the regular-parameter set $R$ is not closed in the ambient parameter space $G \times [-1,1]^{2n+2}$. However, any union of closed simplices that is locally finite in the ambient space is necessarily closed. Theorem 2.8 assumes a locally finite triangulation, and Claim 2.9 uses membership in a piece’s closure $\overline F$. The closed-piece obstruction does not rule out that hypothesis.

The archived `statement_fidelity.md` records a closed-simplex interpretation. The correction above reflects the printed argument’s use of closures.

## Correction (28 December 2026)

We withdraw our criticism of Claim 2.9 that its membership argument fails for open pieces. A model-assisted recheck found that the printed claim uses the closure $\overline F$, so density and local finiteness still give the stated membership even when the pieces are open. We also withdraw our claim that “the first bullet of Theorem 2.8 cannot hold as stated” because our example rules out only an ambient-locally-finite cover by closed pieces and leaves the theorem’s local-finiteness hypothesis unrefuted.

## Boundary

The source’s conditional theorem and the existence of a trans-exponential o-minimal expansion of the real ordered field remain open to this check.

## Files

| File | Purpose |
|---|---|
| `ARGUS_RESULT_1465_TECHNICAL_REPORT.pdf` | Standalone AMS technical report PDF |
| `ARGUS_RESULT_1465_TECHNICAL_REPORT.tex` | AMS LaTeX source |
| [REGULAR_PARAMETER_CLOSED_COVER.pdf](REGULAR_PARAMETER_CLOSED_COVER.pdf) | Standalone technical report PDF |
| [REGULAR_PARAMETER_CLOSED_COVER.tex](REGULAR_PARAMETER_CLOSED_COVER.tex) | LaTeX source for the standalone report |
| `REPORT.md` | Detailed source correspondence and mathematical argument |
| `Main.lean` | Lean 4 formalization of the logical/topological core |
| `lean_check.json` | Lean verification receipt |
| `statement_fidelity.md` | Exact scope and formalization boundary |
| `jacobian-payload.json` | Jacobian symbolic check payload |
| `jacobian-output.json` | Jacobian symbolic check output |
| `EXHAUSTED_BOUNDARY.md` | Additional campaign analytical lemmas and boundary record |
