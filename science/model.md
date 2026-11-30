# The range-reflection problem

A successful projection of one prepared state returns one state. A quantum algorithm may instead need to flip the phase of the entire image of a trial subspace, while acting coherently on independent data. Two projected trial vectors can be far from orthogonal. The definition of the reflection uses their span.

## Input and output

Let $`\mathcal H`$ be a finite-dimensional quantum register, $`P_0`$ a known rank-$`r`$ orthogonal projector and $`\Pi`$ a known acceptance projector. The source is a fixed unitary $`U`$ on $`\mathcal H`$. Define

```math
A=\Pi U P_0,\qquad
S=\operatorname{ran} A,\qquad
\sigma=\sigma_{\min}\!\left(A|_{\operatorname{ran}P_0}\right)>0.
```

The full-column-rank promise gives $`\dim S=r`$. The circuit knows $`r`$ and the known predicates, and the positive singular floor $`\sigma`$ can be arbitrarily small. It uses source calls $`U`$ and $`U^\dagger`$ and known ideal gates. The known operations include coherent predicates for both projectors, phase gates for the amplification schedule, and a circuit mapping indexed basis states to an orthonormal basis of $`\operatorname{ran}P_0`$. The [resource account](resources.md) charges the latter operations separately.

The target has the same Hilbert space as the source. For an optional control qubit let

```math
R_S=I-2P_S,\qquad
V_S=|0\rangle\langle0|\otimes I+|1\rangle\langle1|\otimes R_S ,
```

where $`P_S`$ is the orthogonal projector onto $`S`$. The output channel is conjugation by $`V_S`$ on the control and target, tensored with identity on any external reference. An ordinary reflection follows by setting the control to one. The source, acceptance projector and input subspace are fixed throughout an invocation. The control selects whether to reflect, with the same source parameters in both sectors.

## Stopping and query cost

The processor uses a classical success flag, local measurements and fresh work registers. It halts with probability one for every promised source. Each terminating branch implements the exact channel, and branches that end a trial without success return the original control and target, including their reference correlations. The flag sequence carries no information about that input. The query cost is the expected number of calls to $`U`$ or $`U^\dagger`$ over those flags. In particular it includes all insufficient scale guesses, inverses, and intermediate attempts needed to restore the data.

The [construction](circuit.md) uses no controlled source call. The [lower bound](lower-bound.md) allows controlled forward and inverse calls and adaptive measurements. An instance can be easy when $`S`$ is already known. For example, if $`\operatorname{rank}\Pi=r`$, then $`S=\operatorname{ran}\Pi`$ and a known reflection suffices. The lower bound is worst case over full-column-rank instances in the stated dimensions.

When $`\Pi=I`$, conjugating the known $`P_0`$ reflection by $`U`$ gives the answer directly. Rank loss of the original projected source lies outside the full-column-rank promise. Rank loss in an intermediate filter is allowed and causes that scale to report zero success amplitude.

[Read the upper bound](upper-bound.md) · [Read the lower bound](lower-bound.md) · [Return to the science overview](README.md)
