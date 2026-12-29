# The photon budget and the stellar projection

Use a single output mode, [Q,P]=i and α=(q+ip)/√2. Write N for the number operator. Let G be any fixed nonzero ideal square Gottesman–Kitaev–Preskill codeword, for instance the position comb at 2j√π, j integral, for logical zero. Normalize exp(−τN)G to obtain ψ_τ at τ positive. We optimize squared overlap with ψ_τ over heralded outputs from Gaussian resources.

Allow finite Gaussian circuits with Gaussian measurements, conditioning and destructive photon-number measurements. Require positive success probability for every finite circuit. In each successful branch, sum all resolved photon counts and require that sum to be at most k. Gaussian resources, mode number and squeezing can grow freely. No non-Gaussian ancillas may be supplied. Photons in the unmeasured output do not count.

## A finite-budget identity

Let Π_k project onto number states zero through k. The optimal squared fidelity is

    F(τ,k) = sup over one-mode Gaussian unitaries U of ‖Π_k U ψ_τ‖².

This is the stellar projection principle. In the Bargmann representation a pure Gaussian has an exponential quadratic wavefunction. Multiplication by z and differentiation represent creation and annihilation. A polynomial of total degree j multiplying a Gaussian is mapped by Gaussian unitaries into the same class, since transformed creation operators are affine in creation and annihilation. Gaussian projections preserve the degree bound by Gaussian integration or by coherent evaluation following a Gaussian basis change. Homodyne conditioning follows by the quadrature Gaussian integral. Projection onto r photons differentiates r times and sets the detected variable to zero, raising the bound by at most r. Mixed inputs and discarded modes may be refined by purification and coherent measurement of the purifying systems. The overlap of a mixture is an average.

A final inverse Gaussian transformation taking the exponential factor to vacuum therefore leaves degree at most k. The best normalized approximation in this subspace is the normalized projection. Conversely a one-mode polynomial of degree j ≤ k factors into linear factors z−r_l. Start with the pure Gaussian whose Bargmann function is proportional to

    exp[Σ_l t_l w_l (z−r_l)],      0 < Σ_l |t_l|² < 1,

with all t_l nonzero. The off-diagonal quadratic matrix has norm below one, so the state is normalizable. Project each auxiliary variable w_l onto one photon. The resulting polynomial is the desired product up to a nonzero scalar. For degree zero use vacuum. Undo U on the selected state. The realization uses at most k auxiliaries and admits a vanishing heralding rate in the limit.

## Asymptotic statement

For every integer budget sequence k with kτ → c ≥ 0 finite as τ decreases to zero, F(τ,k) tends to 1−exp(−2c). In particular the leading count at fixed squared fidelity f in (0,1) is ln[1/(1−f)]/(2τ), by monotonicity and bracketing. This formula does not assert that the identity Gaussian basis is exactly optimal at finite energy.

[Continue to the proof](proof.md) · [Related work](../references/RELATED_WORK.md) · [Overview](../README.md)
