# A Gaussian envelope and the global optimization

## Scaled heterodyne distribution

Use the Husimi density Q_ψ(α)=|⟨α|ψ⟩|²/π. Although the ideal comb is unnormalizable, its coherent overlap is well defined. Summing Gaussian overlaps with the two shifted combs gives uniform absolute convergence on compact sets. Stabilizer translations preserve the state up to phase and shift coherent states up to phase. Thus Q_G is continuous and periodic in two independent directions, bounded and of strictly positive cell average. The latter follows also from injectivity of the Bargmann representation.

The number-state series for a coherent state gives the damped density, up to normalization, as

    exp[−(1−exp(−2τ)) |α|²] Q_G(exp(−τ)α).

In the coordinate u=√τ α the first factor tends to exp(−2|u|²), dominated for small τ by exp(−|u|²). The periodic term has cells of diameter O(√τ). Replacing a continuous compactly supported test times the envelope on each cell by its value at one point costs o(1) by uniform continuity. Boundedness and Gaussian tails extend this averaging to normalization. Consequently u converges in distribution to a vector with density

    h(u)=(2/π) exp(−2|u|²).

The factor two comes from damping both sides of the density matrix. The microscopic grid still affects fine measurements.

## Gaussian transformations that depend on τ

In the real plane a Gaussian unitary transforms quadratures by a symplectic matrix S of determinant one and a displacement, denoted b after scaling into u units. Every projection of a heterodyne sample onto a unit vector has the quadrature law in that direction plus independent centered vacuum noise, all in matching units. In u units the added variance is O(τ). Equivalently, the scaled Husimi characteristic function is the corresponding Weyl characteristic function times a Gaussian factor tending to one uniformly on compact frequency sets.

If S and b converge along a sequence to finite limits, the transformed scaled law converges to the affine image of h by these limits. Indeed weak convergence gives uniform convergence of the original characteristic functions on compact sets. The transformed Weyl arguments are S-transposed frequencies with the displacement phase. The vanishing Gaussian factors do not affect this limit. The same argument gives convergence of any scaled input quadrature along a convergent sequence of unit directions.

Suppose instead the largest singular value s of S diverges. Project the scaled output onto its left singular direction. Its law is that of s times a scaled input quadrature plus an arbitrary shift and vacuum noise of vanishing variance. A bounded output interval requires the input to lie in some interval of width O(1/s), except for a vanishing noise tail obtained by enlarging the output interval by one. The maximal probability of such an input interval tends to zero. Otherwise choose a subsequence of converging right singular directions. The limiting quadrature law is Gaussian and atomless, so tightness and weak convergence exclude positive mass on shrinking intervals even if their centers move. With bounded S and diverging displacement, tightness of the undisplaced law similarly forces all bounded disk masses to vanish.

## From a disk to a Fock cutoff

Angular integration eliminates cross terms between number states. For every state, |u|² is distributed as a mixture of τ times Gamma(j+1,1), with mixing probabilities given by its number distribution. The Gamma law is a sum of j+1 unit exponentials, hence stochastically increasing in j. At j=k or k+1 its scaled mean tends to c and variance tends to zero. For any δ positive,

    Pr(|u|² ≤ c−δ) − o(1) ≤ Pr(N ≤ k)
                              ≤ Pr(|u|² ≤ c+δ) + o(1).

The errors are uniform in the state by ordering. A negative lower threshold gives probability zero. This also handles c=0.

For bounded convergent transformations take the limit then δ down to zero. The limiting density gives no mass to a circle. The preimage of the disk of radius √c has area πc. Among sets of that area the centered disk maximizes h-mass, since every superlevel set of h is a concentric disk. Integrating h there gives 1−exp(−2c). Escaping transformations give zero by the upper inequality. Every sequence approaching the supremum has a subsequence in one of these cases, and choosing the identity attains the centered value. This proves the global claim for the [finite-budget model](model.md).

[Model](model.md) · [Finite check](../verification/check.py) · [Learning guide](../learning/README.md) · [References](../references/RELATED_WORK.md)

## Why the best Gaussian frame can move off center

For a damped square grid with l added photons, l ≥ 1 fixed, a displaced truncation disk improves the small-budget fidelity from order c^(l+1) for plain centered Fock truncation to order c. The optimal coefficient also exceeds what any centered ellipse can attain. See the [derivation and assumptions](photon-added-grid.md).
