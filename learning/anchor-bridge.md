# From singular-value amplification to an exact range reflection

Suppose a reversible state-preparation circuit produces several trial vectors, and a coherent test accepts one part of each. The accepted vectors can be nonorthogonal. Their span defines a subspace of interest. The task is to flip the phase of any component of an independent quantum register lying in that span. The register may already be entangled with other data.

## Read the relevant parts of the anchor

Use András Gilyén, Yuan Su, Guang Hao Low, and Nathan Wiebe, [*Quantum singular value transformation and beyond: exponential improvements for quantum matrix arithmetics*](https://arxiv.org/abs/1806.01838v1), arXiv version 1, 5 June 2018. [PDF](https://arxiv.org/pdf/1806.01838#page=16)

- **§3.1, Theorem 5.** Follow how products of rotations on a two-dimensional space create a polynomial response.
- **§3.2, Lemma 14 and Theorem 17.** Follow the invariant planes of a projected unitary and how a single phase sequence acts on all singular directions. Lemma 19 and Fig. 1 show the coherent projector flags and phase operations.
- **§3.4, Theorems 26 and 27.** Follow the inverse-threshold query scale and logarithmic precision dependence. Theorem 26 handles a whole singular window. Theorem 27 specializes the analysis to fixed-point amplitude amplification for one prepared state.

The anchor’s input and output projectors correspond to this project’s $`P_0`$ and $`\Pi`$. Its block $`\widetilde\Pi U\Pi`$ corresponds to $`A=\Pi U P_0`$. Its lower threshold $`\delta`$ corresponds to the trial threshold $`\tau`$. Here the true minimum singular value $`\sigma`$ is unknown, so the circuit tries a descending sequence of thresholds. The phase sequence is charged for every trial. See the [model](../science/model.md) and [upper bound](../science/upper-bound.md).

At threshold $`\tau`$, write $`B=\Pi W_\tau P_0`$ for the amplified block. Each direction of the original singular decomposition retains its input and output vectors. The corresponding singular amplitude changes. Set $`Y=B^\dagger B`$ on the program and $`X=BB^\dagger`$ on the target. Their positive eigenvalues agree. Once the guessed threshold reaches the true minimum, all amplified weights are close to one. These weights set the probability of completing a trial.

## A rank-two trial

Keep two program registers, initialized in the antisymmetric state of a known input basis. That state is the same up to a global phase in every orthonormal basis of the two-dimensional input subspace, including the eigenbasis of $`Y`$. In that eigenbasis it has one term with weights $`a,b`$ in the first and second registers and another with the order reversed and a minus sign.

The coherent signal block on register $`j`$ and the target is $`Y_j-X`$. The first order gives the target block $`(aI-X)(bI-X)`$. Exchanging the order produces the same block, so the two program terms recombine into the original antisymmetric state. The known program preparation can then be undone. The circuit implements this contraction without estimating $`a`$ or $`b`$. See the [characteristic-polynomial circuit](../science/circuit.md).

In an output eigenbasis where $`X=\operatorname{diag}(a,b,0)`$, the arithmetic is explicit.

```math
p(x)=(a-x)(b-x),
\qquad p(X)=\operatorname{diag}(0,0,ab).
```

For positive $`a,b`$, the first two target directions span $`S=\operatorname{ran}(A)`$. Thus $`p(X)=ab(I-P_S)`$. Replacing $`X`$ by zero in the signal block produces the matched scalar $`abI`$. If a threshold choice produces a zero weight, both compressed blocks vanish and that trial cannot accept.

Four equally weighted circuit arms have compressed actions $`-abI,p(X),p(X),0`$. For an active control, the combined block is $`ab(I-2P_S)/4`$. For an inactive control, the two polynomial arms also use $`X=0`$, so the combined block is $`abI/4`$. The circuit uses the same scalar $`ab/4`$ on both control sectors.

Take a target-reference state $`(|u_1\rangle_D|0\rangle_R+|u_3\rangle_D|1\rangle_R)/\sqrt2`$, where $`u_1`$ is the first output direction and $`u_3`$ the third. A successful trial with the control initially in $`|+\rangle`$ gives

```math
\frac{|{-}\rangle_C|u_1\rangle_D|0\rangle_R+
      |{+}\rangle_C|u_3\rangle_D|1\rangle_R}{\sqrt{2}}.
```

The reference never enters the circuit. The common accepting scalar makes the signal measurement insensitive to which component of this joint state is present. When the initial signal test fails, the circuit alternates forward and inverse tests until either it applies the controlled reflection or restores the original joint input. The [restoration argument](../science/upper-bound.md) establishes this for every input and reference.

## Continue from the example

1. Generalize the two-weight polynomial to $`r`$ weights using one known antisymmetric program and one signal block per register. This yields exact phase action for every accepting trial. See the [circuit](../science/circuit.md).
2. Combine state restoration with descending thresholds. Once every amplified weight is sufficiently large, each trial has a constant chance of success and the expected cost of later scales is summable. See the [upper bound](../science/upper-bound.md).
3. Follow the finite-query truncation in the [lower bound](../science/lower-bound.md). Colliding reversible sources constrain the early-success probability, which vanishes to high order when the singular angles shrink together.

The gap between the upper and lower bounds is logarithmic in rank. The [resource account](../science/resources.md) explains the known-basis and phase-operation assumptions that accompany that query statement.
