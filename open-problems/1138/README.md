# Result 1138

## Universal Isotropy and Genus-Proportional Integral Hodge Defects on Dyadic Enriques Products

**Status:** `independently_verified` (`publishable_theorem`, `novelty_status=verified_new`)<br>
**Resolved scope:** Explicit dyadic Enriques surface S_new over Q(sqrt(2)) with Picard torsion G_(pi,pi) such that for EVERY smooth projective complex curve C of genus g >= 1, the correspondence pullback A_C in H^1(C, F_2) is totally isotropic and the degree-4 integral Hodge defect of C x S_new has F_2-dimension at least g<br>
**Field:** algebraic geometry and Hodge theory

## Summary

We construct an explicit Enriques surface $S_{\mathrm{new}}$ over $\mathbb{Q}(\sqrt{2})$ cut out by a triple of $G_{(\pi,\pi)}$-invariant quadrics ($\pi^2=2$) whose smooth projective model over the dyadic discrete valuation ring $R_0 = \mathbb{Z}[\pi]_{(\pi)}$ has finite-flat relative Picard torsion scheme $G_{(\pi,\pi)} = \mathrm{Spec}\,R_0[s]/(s^2-\pi s)$ with special fiber $\alpha_2$. Using Knudsen--Mumford determinants of cohomology, Raynaud's specialization of the Picard functor on semistable curve models, SGA~7~I Poincaré biextensions, and $BT_1$ group-scheme identities in residue characteristic two, we prove a universal isotropy theorem: for \emph{every} smooth projective connected complex curve $C$ of genus $g \ge 1$ (with no arithmetic, good-reduction, or ``very general'' hypothesis on $C$), the correspondence pullback subspace $A_C = \{Z^*\alpha : Z \in \mathrm{CH}_1(C \times S_{\mathrm{new}})\} \subset H^1(C,\mathbb{F}_2)$ is totally isotropic for the cup-product pairing. Consequently, $\dim_{\mathbb{F}_2} A_C \le g$, and the degree-four integral Hodge defect group $D_C$ of the threefold $C \times S_{\mathrm{new}}$ satisfies $\dim_{\mathbb{F}_2} D_C = 2g - \dim_{\mathbb{F}_2} A_C \ge g$ for every curve $C$ of genus $g \ge 1$.

## Correction (28 December 2026)

The original report described the correspondence homomorphism as finite flat over any semistable model. A model-assisted recheck found that the zero correspondence already gives a nonflat map. The corrected report states the homomorphism for proper regular semistable curve models and identifies the source group scheme as finite flat.

## Open Boundaries

- The classical rational Hodge conjecture on smooth projective complex varieties

## Files

| File | Purpose |
|---|---|
| `ARGUS_RESULT_1138_TECHNICAL_REPORT.pdf` | Standalone technical report PDF |
| `ARGUS_RESULT_1138_TECHNICAL_REPORT.tex` | LaTeX source for the technical report |
| `universal_isotropy.md` | Mathematical proof / verification artifact |
| `dyadic_theorem.md` | Mathematical proof / verification artifact |
| `family_theorem.md` | Mathematical proof / verification artifact |
| `marked_dyadic.md` | Mathematical proof / verification artifact |
| `verify_dyadic.py` | Mathematical proof / verification artifact |
| `verify_family.py` | Mathematical proof / verification artifact |
| `verification-summary.json` | Structured verification summary |
