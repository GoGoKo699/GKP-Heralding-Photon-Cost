# Photon cost of heralding a square GKP grid

**How closely can a Gaussian experiment approximate a square grid state with k photons in the heralding detectors?** For a fixed ideal codeword damped in amplitude by exp(−τN), the optimal squared fidelity tends to **1−exp(−2c)** as τ tends to zero and kτ tends to c.

| Scaled photon count c | Limiting fidelity |
|---|---|
| ½ | 0.6321 |
| 1 | 0.8647 |
| 2 | 0.9817 |

Truncate the damped target in the Fock basis, factor its Bargmann polynomial, then condition on one photon in each auxiliary mode. Arbitrary Gaussian changes of basis give no leading gain. Every successful branch counts all destructively measured photons. Its probability can be arbitrarily small, so this is a fidelity limit without a production-rate guarantee.

## Read the argument

- [The photon budget and the stellar projection](science/model.md)
- [A Gaussian envelope and the global optimization](science/proof.md)
- [Learning guide and 30 milestones](learning/README.md)
- [Related work and bibliography](references/RELATED_WORK.md)
- [Reading routes for language models](llms.txt)

## Reproduce the example

Use Python 3.10 or later with NumPy. From the repository root run

~~~sh
python3 verification/check.py
~~~

For kτ=1 the logical-zero projection gives about 0.858, 0.861 and 0.868 at τ=0.02, 0.01 and 0.005. A finite comb and a number cutoff of 12k test the normalization numerically. The asymptotic optimization is analytic.

## Why the best Gaussian frame can move off center

For a damped square grid with l added photons, l ≥ 1 fixed, a displaced truncation disk improves the small-budget fidelity from order c^(l+1) for plain centered Fock truncation to order c. The optimal coefficient also exceeds what any centered ellipse can attain.

[Proof and scope](science/photon-added-grid.md) · [Reproduce the calculation](verification/README.md#photon-added-grid)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
