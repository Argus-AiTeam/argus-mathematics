# Result 2338

## Diophantine Obstructions, Affine Orthogonal Runge Theorems, and Degree-512 Extraspecial Covers for Multiplicity Five in Pascal's Triangle

**Status:** `independently_verified` (`publishable_theorem`, `novelty_status=verified_new`)<br>
**Resolved scope:** For m(a)=5 counting left-half representations including column 1, omega(a) >= 7 and K(a) >= 8; omega(a) >= 14 when the four nontrivial columns are {5,6,7,8}; sharp affine orthogonal Runge theorem for G_g = F_2^(2g) semidirect O^+_(2g)(2), two-power theta-tower holomorph image, and degree-512 genus-1537 nonabelian extraspecial 2_+^(1+8) Runge obstruction<br>
**Field:** Diophantine equations and algebraic number theory

## Summary

In connection with Erd\H{o}s Problem~\#849 on integers occurring with multiplicity at least five in Pascal's triangle, we establish four unconditional arithmetic and Galois-theoretic results. First, if an integer $a\ge2$ has exactly five representations in the left half, including $\binom{a}{1}$, then the largest nontrivial column $K(a)$ is at least $8$ and $a$ has at least $7$ distinct prime divisors. If the four nontrivial columns are $5,6,7,8$, then $a$ has at least $14$ distinct prime divisors. Second, for every $g \ge 3$, the affine orthogonal group $G_g = \mathbb{F}_2^{2g} \rtimes O^+_{2g}(2)$ first admits an intransitive subgroup at index $2^{2g}-2^g$. Third, on the genus-four $(5,6)$ collision curve $C$, the two-power $\theta$-compatible multiplication tower achieves the full affine Kummer holomorph image. Fourth, descending to the nonabelian pro-$2$ fundamental group quotient, we construct the pointed degree-$512$, genus-$1537$ extraspecial cover $(Z,z_x) \to (C,x)$ with geometric deck group $E = 2_+^{1+8}$ and prove via Griess's nonsplit extension $1 \to \mathrm{Inn}(E) \to \mathrm{Aut}(E) \to O_8^+(2) \to 1$ that its arithmetic pole permutation image is the full holomorph $\mathrm{Hol}(E) = E \rtimes \mathrm{Aut}(E)$, obstructing the direct Runge pole condition over every number field $K$.

## Correction (28 December 2026)

The original report claimed a prime-divisor bound on $n-k$ for any nontrivial binomial collision. A model-assisted recheck found that $\binom{14}{6}=\binom{15}{5}$ contradicts it. The corrected bound concerns the common value $a$ when it has exactly five left-half representations, including column 1.

## Open Boundaries

- Complete classification of all integers appearing at least five times in Pascal's triangle

## Reproduce

From the repository root, after `python -m pip install -r requirements.txt`:

```bash
python open-problems/2338/affine_orthogonal_runge_verify.py verify
```

It recomputes the certificate for the affine orthogonal theorem and compares it with the published one, in under a second. The `g=4` enumeration is read from its recorded certificate, not rerun. The `execute` action needs the Argus runtime, which is not in this repository.

## Files

| File | Purpose |
|---|---|
| `ARGUS_RESULT_2338_TECHNICAL_REPORT.pdf` | Standalone technical report PDF |
| `ARGUS_RESULT_2338_TECHNICAL_REPORT.tex` | LaTeX source for the technical report |
| `k8_56_extraspecial_runge_theorem.md` | Mathematical proof / verification artifact |
| `k8_56_theta_two_power_runge_theorem.md` | Mathematical proof / verification artifact |
| `k8_56_theta_two_power_runge_publication.md` | Mathematical proof / verification artifact |
| `affine_orthogonal_runge_theorem.md` | Mathematical proof / verification artifact |
| `affine_orthogonal_runge_verify.py` | Mathematical proof / verification artifact |
| `k8_56_theta_true_descent_global_saturation_sprime_proof.md` | Mathematical proof / verification artifact |
| `affine_orthogonal_runge_certificate.json` | Certificate the replay is compared with |
| `affine_orthogonal_runge_jacobian_*.json` | Recorded input, contract, output and status of the group-order computation |
| `k8_56_theta_2cover_extension_stability_certificate.json` | Recorded `g=4` enumeration used as input |
| `verification-summary.json` | Structured verification summary |
