# Expected-query upper bound

The range-reflection task in the [model](model.md) has an ideal circuit using $`O(r\log(r+1)/\sigma)`$ expected source calls. Every successful transcript implements the controlled reflection exactly. The filter affects the frequency of success. A polynomial identity determines the operator applied on each success.

## 1. Fixed-point filter

Take the singular directions $`v_i`$ of $`A^\dagger A`$ on the input subspace. For singular value $`s_i\in(0,1)`$, the vector $`Uv_i`$ splits into a normalized accepted direction $`u_i`$ and a normalized rejected direction $`w_i`$. Its amplitudes are $`s_i`$ and $`\sqrt{1-s_i^2}`$, with those directions orthogonal. For distinct indices, the corresponding planes are orthogonal because the two Gram matrices of the projected components are diagonal. On each plane the known acceptance projector selects $`u_i`$, and the conjugated input projector selects $`Uv_i`$. For $`s_i=1`$, the one-dimensional common subspace is invariant.

Use the generalized Grover sequence of [Yoder, Low and Chuang, Eqs. (1), (13)–(14)](https://arxiv.org/html/1409.3305v2) in those planes. Set $`\delta=1/(2\sqrt r)`$ and take an odd length $`L`$ at least $`\log(2/\delta)/\tau`$. With $`\ell=(L-1)/2`$, their iterate is $`G(\alpha_j,\beta_j)=-S_{UP_0U^\dagger}(-\alpha_j)S_\Pi(\beta_j)`$, where $`S_Q(\phi)=I+(e^{i\phi}-1)Q`$. The source sequence is the ordered product $`G_\ell\cdots G_1U`$. The phases depend only on $`L`$ and $`\delta`$. Each iterate uses one $`U`$ and one $`U^\dagger`$ for its conjugated input phase. Their success polynomial gives

```math
B=\Pi W_\tau P_0=\sum_{i=1}^r b_i |u_i\rangle\langle v_i|,\qquad
|b_i|^2\ge1-\frac{1}{4r}\quad\text{if }s_i\ge\tau .
```

The selected phase sequence acts in the same planes even for an overly large guess. It may then yield small or zero $`b_i`$. The total number of source calls in $`W_\tau`$ is $`O(\log(r+1)/\tau)`$.

## 2. Evaluate the characteristic polynomial on the target

Let $`y_i=|b_i|^2`$, $`X=BB^\dagger`$, and $`Y=B^\dagger B`$. Use the [zero-block circuit](circuit.md#2-encode-one-difference-of-gram-operators) for each $`D_j=Y_j-X`$. Each term of the known wedge has the same multiset of eigenvalues $`y_1,\ldots,y_r`$. After applying the product of the $`D_j`$, the wedge factors from the target with its original phase, and the target operator is

```math
p(X)=\prod_{i=1}^{r}(y_i I-X),\qquad
t=\prod_{i=1}^{r}y_i .
```

On every basis direction of $`S`$ with $`y_i>0`$ the corresponding factor vanishes. If all $`y_i`$ are positive, each remaining direction lies in $`S^\perp`$ and sees the value $`p(0)=t`$. If any $`y_i`$ vanishes, $`p(0)=0`$ and the polynomial vanishes on the entire spectrum. In both cases

```math
p(X)=t(I-P_S).
```

The scalar operator from the same circuit with $`X=0`$ is $`tI`$. The two sectors of the four-way selector therefore give the common scalar times their respective unitaries. For the active sector, $`-tI+2p(X)=tR_S`$. For the idle sector, $`-tI+2tI=tI`$. The signal block of the resulting unitary $`F_\tau`$ is $`(t/4)V_S`$.

## 3. Rewind and account for every trial

Let $`P`$ project onto the signal-zero space of $`F_\tau`$. Via the natural identification of that space with the control and target, write $`PF_\tau P=\sqrt{p}\,V_S`$ with $`p=(t/4)^2\le 1/16`$. For a normalized input $`|\psi\rangle`$ in the signal subspace, define its failure vector

```math
|f_\psi\rangle=\frac{(I-P)F_\tau|\psi\rangle}{\sqrt{1-p}} .
```

The failure map is an isometry. The $`P`$ component of $`F_\tau^\dagger|f_\psi\rangle`$ is $`\sqrt{1-p}|\psi\rangle`$. If $`p>0`$, the normalized orthogonal component is another isometric image, $`|g_\psi\rangle`$. Unitarity then gives

```math
F_\tau|g_\psi\rangle=-\sqrt{1-p}\,V_S|\psi\rangle+\sqrt p\,|f_\psi\rangle.
```

Thus the checks after the initial failure alternate between restoring the input and applying the desired operation. Each check exits with probability $`1-p`$, and any continued failure produces the same failure vector on its corresponding side up to a scalar. If $`p=0`$, the first inverse check restores with certainty. The identities are linear maps on the full control and target and extend with identity to an arbitrary reference. Conditional phases are common scalars. Each complete trial uses at most $`1+1/(1-p)`$ expected forward or inverse block invocations.

When $`\tau\le\sigma`$, the scalar satisfies $`t\ge (1-1/(4r))^r\ge3/4`$. A trial succeeds at least on its first check, whose probability is at least $`9/256`$. With 32 trials at a scale, the probability of still needing another scale is then at most $`(1-9/256)^{32}<1/2`$. At every attempted scale a trial uses $`O(r\log(r+1)/\tau)`$ expected source calls. The cost through the first sufficient dyadic scale is bounded by a doubling sum dominated by its last term. After that scale, costs double but reach probabilities shrink by a factor strictly below one half. Their weighted sum has the same order, and the probability of never halting is zero.

[Lower bound](lower-bound.md) · [Circuit](circuit.md) · [Resources](resources.md)
