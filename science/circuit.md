# The reflection circuit

Hold the unknown target and any external reference throughout. Prepare a separate program of $`r`$ registers inside the known input subspace. All scale choices depend only on the classical success flags.

## 1. Filter the source in its principal planes

For a guessed floor $`\tau`$, form a fixed-point sequence $`W_\tau`$ by applying the source and then alternating known phase shifts about $`UP_0U^\dagger`$ and $`\Pi`$. A phase about $`UP_0U^\dagger`$ is implemented by conjugation with $`U`$. Each singular input of $`A`$ evolves in the plane of its accepted and rejected components, so the filter changes its accepted amplitude while preserving its accepted direction. [Filter length and phases](upper-bound.md#1-fixed-point-filter)

Write $`B=\Pi W_\tau P_0`$, $`X=BB^\dagger`$ on the target and $`Y=B^\dagger B`$ on a program register.

## 2. Encode one difference of Gram operators

For any projector $`Q`$, a coherent predicate writes its membership to a qubit. To compress a unitary $`F`$ in the $`Q`$ sector and use identity off that sector, write the predicate, apply $`F`$ conditional on membership, then uncompute the predicate. The zero-flag block is $`(I-Q)+QFQ`$ regardless of whether $`F`$ preserves $`Q`$.

With $`Q=\Pi`$ and $`F=W_\tau (I-2P_0)W_\tau^\dagger`$, this gives $`I-2X`$. With $`Q=P_0`$ and $`F=W_\tau^\dagger(I-2\Pi)W_\tau`$, it gives $`I-2Y`$. When a selector disables $`F`$, keep its source calls and disable the known middle reflection. The pair of source sequences then cancels. All opaque calls are forward or inverse without quantum control.

Prepare a selector in an equal superposition of two values, use its values to select $`I-2X`$ and $`-(I-2Y_j)`$, and unprepare it. The compressed block on target and the $`j`$th program register is

```math
D_j=Y_j-X .
```

The minus sign is a phase on the selector. If the target-Gram reflection is disabled in the first arm, the corresponding block is $`Y_j`$.

## 3. Use the known alternating program

For any ordered orthonormal input basis $`e_1,\ldots,e_r`$, prepare the normalized alternating tensor

```math
|\omega_0\rangle=\frac{1}{\sqrt{r!}}\sum_{\pi\in S_r}
\operatorname{sgn}(\pi)\,|e_{\pi(1)}\rangle\otimes\cdots\otimes|e_{\pi(r)}\rangle .
```

One way to prepare it is to generate a uniform superposition of permutation codes, map each code to the permutation and its sign, and erase the code by reconstructing it from the ordered basis labels. Apply the known basis map on each program register. Run the inverse circuit at the end.

Use one fresh set of block flags for each $`D_j`$. Distinct flags make the joint zero block the operator product. In an eigenbasis of $`Y`$ on the input subspace, every permutation in $`|\omega_0\rangle`$ applies the same polynomial $`p(X)=\prod_i(y_i I-X)`$ to the target. Consequently the compressed program returns to its initial wedge state. This step never measures or identifies a singular vector. [Polynomial identity](upper-bound.md#2-evaluate-the-characteristic-polynomial-on-the-target)

## 4. Match both control sectors

Use a two-qubit uniform selector to combine four blocks with equal coefficients.

| Selector | Operator before averaging |
| --- | --- |
| 00 | Negative product with target Gram disabled |
| 01 | Product with target Gram enabled when the operation control is one |
| 10 | The same product and operation control |
| 11 | Zero signal block, produced by flipping a work flag |

Prepare and unprepare the selector with Hadamards. Between them, the source sequences are still run without source control, and switches act only on the known predicates and phases. The two positive arms coincide and can share one implementation. The full zero block is $`(t/4)V_S`$, with $`t=\prod_i y_i`$. Both control sectors have the same scalar, so the signal measurement preserves their relative phase.

## 5. Measure and rewind

Measure whether all signal work returned to zero. On success, return the target and its control. After failure, apply the inverse block circuit and test the same subspace. Inverse success restores the original quantum input. After an inverse failure, apply the forward circuit again and test. Alternate until one check succeeds. If the input is restored, try again at the current scale or move to the next scale after the allotted trials.

Use 32 complete trials at each $`\tau=1,1/2,1/4,\ldots`$ until success. [Rewinding and expected cost](upper-bound.md#3-rewind-and-account-for-every-trial)

[Model](model.md) · [Resource account](resources.md) · [Finite verification](../verification/README.md)
