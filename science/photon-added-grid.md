# Why the best Gaussian frame can move off center

[Overview](../README.md) · [Starting result](proof.md) · [Finite check](../verification/check_photon_added_grid.py)

## A different optical target

Keep the [heralding budget](model.md), including positive branch probability with no rate floor. For a fixed integer l ≥ 1, the target is now the normalized vector obtained by applying l creation operators to the grid **after** damping by exp(−τN). This is a target specification, with no supplied non-Gaussian resource. All destructive photon counts used to prepare any approximation are still charged.

As τ tends to zero with kτ → c > 0, the optimum squared fidelity tends to

```math
F_{\ell}(c)=\max_{\mathrm{area}(E)=\pi c}\int_E h_{\ell}(u)\,du,
```

```math
h_{\ell}(u)=\frac{2^{\ell+1}}{\pi\ell!}|u|^{2\ell}e^{-2|u|^2},
```

where E ranges over filled ellipses anywhere in the real plane. After a common rotation, only the aspect ratio and two displacement coordinates remain. In particular,

```math
F_{\ell}(c)\sim \frac{2\ell^\ell e^{-\ell}}{\ell!}\,c\qquad(c\downarrow 0).
```

Plain centered Fock truncation gives instead

```math
1-e^{-2c}\sum_{j=0}^\ell\frac{(2c)^j}{j!}\sim\frac{(2c)^{\ell+1}}{(\ell+1)!}.
```

This order comparison takes the grid limit first. It concerns overlap and does not bound heralding probability.

## The radial weight and the optimization

The coherent-state bra acting on a creation operator acquires a factor of conjugate α. In u=√τ α units the Husimi law is therefore the old law reweighted by |u|^(2l), after normalization. The periodic-density proof in the [Gaussian envelope calculation](proof.md) passes to this polynomial weight by Gaussian domination. The radial integral normalizing the extra factor is l!/2^l. Both density formulas follow.

The finite projection identity applies to any pure one-mode target. The compactness argument for Gaussian frames uses tightness, convergence of scaled quadratures and absence of atoms in every limiting quadrature. The new smooth radial law has all three properties by the same characteristic-function argument. An escaping frame therefore has vanishing projection mass. Bounded frames have subsequential limits, and disk boundaries have zero probability. Their inverse images of the disk of radius √c are precisely the stated ellipses, since a real two-dimensional linear map is symplectic exactly when its determinant is one. Each fixed limiting displacement is realized by an optical displacement scaled by 1/√τ. The Gamma comparison between the disk and the Fock cutoff is independent of the state. A centered disk gives positive mass, so escape cannot maximize, proving attainment and the variational limit.

## A displaced receiver for low budgets

Every set of area πc has mass at most πc times the maximum density. That maximum occurs on the circle of squared radius l/2. Center a disk there. Continuity supplies the same coefficient in the small-area limit. The corresponding preparation displaces the target for truncation, factors the resulting polynomial as in the original construction and undoes the Gaussian displacement. No squeeze is needed to obtain the first-order gain. In contrast, direct radial integration about the origin yields the centered expression.

In fact a sequence of centered **ellipses** cannot reach the same leading coefficient. Each contains its half-size concentric copy of one quarter the area. If the mean density on the ellipse approached the maximum, a uniformly sampled point would concentrate in radius near √(l/2), since the maximum is strict in radius and the tails vanish. Half the sampled point lies near half that radius, but is uniform on the smaller copy. Its mean density must also approach the maximum by the fixed area ratio, a contradiction. This explains why translating the frame is essential even with unlimited squeezing.
