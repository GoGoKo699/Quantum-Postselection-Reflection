# Query lower bound

For every rank $`r\geq 1`$ and every $`0<\sigma\leq 1`$, there are full-column-rank inputs to the [reflection problem](model.md) on a space of dimension $`3r`$ that require at least $`r/(4\pi e\sigma)`$ expected source queries. The algorithm must be exact throughout the full-rank promise. The proof allows inverse and coherently controlled queries, arbitrary oracle-independent processing and adaptive stopping. A power-of-two register can accommodate the example by padding with idle dimensions.

## A family of independent source rotations

Take an orthonormal basis $`g_i,f_{i,0},f_{i,1}`$ for $`i=1,\ldots,r`$. Let $`P_0`$ project onto the span of the $`g_i`$, and let $`\Pi`$ project onto the span of all the $`f_{i,b}`$. The known projectors are fixed throughout the family.

Choose a hidden bit vector $`b=(b_1,\ldots,b_r)`$ and rotation angles $`\boldsymbol\theta=(\theta_1,\ldots,\theta_r)`$. In each plane $`\mathrm{span}\{g_i,f_{i,b_i}\}`$, let $`U_b(\boldsymbol\theta)`$ rotate by angle $`\theta_i`$, so that

```math
U_b(\boldsymbol\theta)g_i
=\cos\theta_i\,g_i+\sin\theta_i\,f_{i,b_i}.
```

The unitary fixes the remaining direction $`f_{i,1-b_i}`$ in each triple. The singular values of the projected block on $`\mathrm{ran}\,P_0`$ are $`|\sin\theta_i|`$. Whenever each is positive, the image is $`S_b=\mathrm{span}\{f_{i,b_i}:1\leq i\leq r\}`$, and the controlled reflection channel $`\mathcal R_b`$ is independent of the angles.

Changing bit $`b_i`$ changes the channel. For example, fix the control to one and apply the reflection to $`(g_i+f_{i,b_i})/\sqrt{2}`$. One reflection changes the relative sign and the other preserves it. At $`\theta_i=0`$, the two source unitaries that differ only in $`b_i`$ coincide.

## Early outputs have the exact channel

For a nonnegative integer $`q`$, let $`\mathcal N_{b,q}(\boldsymbol\theta)`$ be the completely positive trace-nonincreasing map of runs that halt by query $`q`$, with the classical record and work registers traced out. On promised instances, the eventual channel is $`\mathcal R_b`$. The difference $`\mathcal R_b-\mathcal N_{b,q}`$ is the completely positive map of runs that halt later. The Choi matrix of $`\mathcal R_b`$ has rank one. Positive semidefinite domination therefore gives

```math
\mathcal N_{b,q}(\boldsymbol\theta)
=p_{b,q}(\boldsymbol\theta)\,\mathcal R_b.
```

The scalar is the probability of halting by query $`q`$, independent of the signal input on the promise. At every angle, define $`p_{b,q}`$ by taking the trace of the cutoff map on a fixed normalized signal input. Then $`0\leq p_{b,q}\leq 1`$ even outside the full-rank promise. Only the cutoff experiment is needed to define this probability.

## Query cutoffs give trigonometric polynomials

Pad the cutoff experiment with idle slots and allow the query gate $`I\oplus U_b(\boldsymbol\theta)\oplus U_b(\boldsymbol\theta)^\dagger`$ in each slot. This gate lets the algorithm choose the forward, inverse or idle call coherently. Each matrix entry of the gate has multivariate Fourier support in $`\{0,\pm e_1,\ldots,\pm e_r\}`$, where $`e_i`$ is the $`i`$-th coordinate vector. Each gate applied to a density operator increases total Fourier degree by at most two. The interleaved quantum operations and classical decisions have oracle-independent coefficients as maps on the quantum and record registers. The entries of $`\mathcal N_{b,q}`$ and $`p_{b,q}`$ thus have Fourier degree at most $`2q`$, using total degree $`\sum_i |k_i|`$ for the frequency $`k`$. This is the density-operator form of the quantum [polynomial method](../references/RELATED_WORK.md#polynomial-lower-bounds).

If the number of free steps between queries is unbounded, first truncate those steps and then take the limit. The cutoff maps converge pointwise through the increasing set of accepted histories. Each entry belongs to the same finite-dimensional space of trigonometric polynomials, so convergence on a fixed Fourier interpolation grid implies convergence of its coefficients and preserves the degree bound.

The equality $`\mathcal N_{b,q}=p_{b,q}\mathcal R_b`$ holds for angles in an open box inside the promise. Both sides are finite trigonometric polynomials, so the equality extends to every real angle vector. At $`\theta_i=0`$, the cutoff maps for $`b`$ and $`b\oplus e_i`$ coincide because both the forward and inverse source gates coincide. Their ideal channels are distinct and trace preserving, so the only common nonnegative multiple is the zero map. Hence

```math
p_{b,q}(\theta_1,\ldots,\theta_{i-1},0,\theta_{i+1},\ldots,\theta_r)=0
\qquad (1\leq i\leq r).
```

## The diagonal zero forces the query cost

Every nonzero Taylor monomial of $`p_{b,q}`$ about the origin contains every angle variable. Thus the diagonal polynomial

```math
h_{b,q}(t)=p_{b,q}(t,\ldots,t)
```

vanishes to order at least $`r`$ at zero. It has degree at most $`2q`$ and is bounded between zero and one on the real line. Repeated application of the [trigonometric Bernstein inequality](../references/RELATED_WORK.md#polynomial-lower-bounds) gives $`\|h_{b,q}^{(r)}\|_\infty\leq (2q)^r`$. Taylor's theorem, $`r!\geq (r/e)^r`$ and $`\arcsin\sigma\leq \pi\sigma/2`$ imply

```math
h_{b,q}(\arcsin\sigma)
\leq \frac{(2q\arcsin\sigma)^r}{r!}
\leq \left(\frac{\pi e q\sigma}{r}\right)^r.
```

At these angles each singular value equals $`\sigma`$. An expected query count of zero would give unit success at a zero-query cutoff, contradicting the bound. If $`\mu>0`$ is the finite expected query count there, Markov's inequality at $`q=\lfloor 2\mu\rfloor`$ gives $`h_{b,q}(\arcsin\sigma)\geq 1/2`$. Hence $`\mu\geq r/(4\pi e\sigma)`$. Infinite expected cost already satisfies the lower bound. The same proof at $`r=1`$ gives $`\Omega(1/\sigma)`$ from one collision.

## Consequences of the promise

The lower bound also applies to an algorithm told a floor $`0<\gamma<1`$ and required to be exact whenever $`\sigma\geq\gamma`$. The identity of cutoff maps still holds on an open angle box. The bound can then be evaluated at any $`\sigma\geq\gamma`$. The special promise $`\gamma=1`$ specifies that the source already maps the known input subspace entirely into the accepted subspace. Under that promise, conjugating the known controlled reflection about $`P_0`$ by $`U`$ gives the answer in two queries.

A uniform finite exact query cap would make $`p_{b,q}`$ identically one on an open box, contradicting the forced zeros. Thus exact reflection needs a variable stopping time on the full-rank promise, even with any supplied subunit floor. For a particular finite cutoff, the probability of exact completion vanishes as the equal-angle source approaches rank loss. The [upper bound](upper-bound.md) achieves finite expectation at each positive singular scale.
