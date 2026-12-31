# Learning guide · Photon cost of heralding a square GKP grid

## Bridge from the literature

Read [Christian Weedbrook et al., *Gaussian Quantum Information*](https://arxiv.org/pdf/1110.3234v1), arXiv:1110.3234v1, §§II.A–C and II.E.

Translate the review’s quadrature normalization to [Q,P]=i before identifying the coherent amplitude. Vacuum quadrature noise then has variance 1/2. The sections on Gaussian transformations and heterodyne measurement give the affine transformation of quadratures and its Gaussian measurement noise. The grid average, photon projection and uniform treatment of unbounded squeezing are additional steps here.

## Map of the argument

Thirteen steps connect physical heralding with the projection formula. The rest explain why the large-energy limit controls even a moving Gaussian basis. The prerequisite column gives the preceding step in a cumulative route. The linked questions point to the relevant scientific account. The closing steps combine the separate estimates into the physical conclusion.

### Background and preliminaries

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M01 | [Which mode is retained?](../science/model.md) | Distinguish the target from detected auxiliaries. | Source bridge |
| M02 | [Where is the grid?](../science/model.md) | Describe the logical-zero comb in position space. | M01 |
| M03 | [How is it regularized?](../science/model.md) | Apply damping to number amplitudes before normalization. | M02 |
| M04 | [Which photons count?](../science/model.md) | Sum every detection on an accepted path. | M03 |
| M05 | [Why can acceptance be rare?](../science/model.md) | Separate a positive probability from a uniform rate guarantee. | M04 |
| M06 | [What does a Gaussian look like?](../science/model.md) | Represent it by an exponential quadratic. | M05 |
| M07 | [How are photon operations encoded?](../science/model.md) | Match creation and annihilation to multiplication and differentiation. | M06 |
| M08 | [How do Gaussian operations act?](../science/model.md) | Bound the residual polynomial degree. | M07 |
| M09 | [What does detection add?](../science/model.md) | Differentiate in the measured mode and set its variable to zero. | M08 |
| M10 | [How do mixtures enter?](../science/model.md) | Refine discarded systems without raising the bound. | M09 |
| M11 | [Why truncate after a basis change?](../science/model.md) | Undo the final Gaussian state and project. | M10 |
| M12 | [Can every polynomial be realized?](../science/model.md) | Use one photon per linear factor. | M11 |
| M13 | [What is left to optimize?](../science/model.md) | Reduce all heralding protocols to the Fock projection formula. | M12 |

### Narrative and innovation

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M14 | [How does a comb overlap a coherent state?](../science/proof.md) | Sum the translated Gaussian amplitudes. | M13 |
| M15 | [Why average by cells?](../science/proof.md) | Use the two independent stabilizer periods. | M14 |
| M16 | [Which envelope appears?](../science/proof.md) | Square the amplitude damping factor. | M15 |
| M17 | [Which scale grows?](../science/proof.md) | Rescale α to u so the envelope stays finite. | M16 |
| M18 | [Why does fine structure wash out?](../science/proof.md) | Average compact tests then control the tails. | M17 |
| M19 | [How does heterodyne noise enter?](../science/proof.md) | Separate a quadrature from a vacuum contribution. | M18 |
| M20 | [Which transformations converge?](../science/proof.md) | Pass bounded matrices through characteristic functions. | M19 |
| M21 | [What if squeezing diverges?](../science/proof.md) | Project onto the stretched singular direction. | M20 |
| M22 | [Can translation restore bounded mass?](../science/proof.md) | Use the uniform shrinking-interval bound. | M21 |
| M23 | [Why consider the radius?](../science/proof.md) | Integrate away off-diagonal number terms. | M22 |
| M24 | [Which distribution represents a Fock state?](../science/proof.md) | Normalize the Gamma density of the squared radius. | M23 |
| M25 | [How is the cutoff located?](../science/proof.md) | Concentrate the two Gamma variables bracketing k. | M24 |
| M26 | [Why are the errors uniform?](../science/proof.md) | Use stochastic ordering in photon number. | M25 |
| M27 | [What area does the disk probe?](../science/proof.md) | Apply determinant one to its preimage. | M26 |
| M28 | [Why does the centered disk win?](../science/proof.md) | Integrate intersections with radial superlevel sets. | M27 |
| M29 | [What makes the bound attainable?](../science/proof.md) | Project in the original basis and use polynomial heralding. | M28 |
| M30 | [Which cost has been determined?](../science/proof.md) | Convert the limiting overlap into a count at fixed fidelity and separate the success rate. | M29 |

[Overview](../README.md) · [Bibliography](../references/RELATED_WORK.md) · [Worked check](../verification/check.py)

## Why the best Gaussian frame can move off center

What happens to the best small disk when photon addition suppresses the entire center of the limiting density?

[Starting result](../science/proof.md) · [Solution](../science/photon-added-grid.md) · [Finite example](../verification/check_photon_added_grid.py)
