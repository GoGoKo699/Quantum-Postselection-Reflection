# Quantum Postselection Reflection

How can a reversible source and an acceptance test give a phase reflection about the entire accepted subspace? The circuit in this repository applies that reflection to independent quantum data, including input entangled with a reference.

Let $`U`$ be the reversible source, $`P_0`$ a known rank-$`r`$ input projector, and $`\Pi`$ a known acceptance projector. Suppose $`\Pi U P_0`$ has full column rank on the input subspace. Write $`S=\operatorname{ran}(\Pi U P_0)`$ and let $`\sigma>0`$ be its smallest singular value on that subspace. The desired reflection is $`R_S=I-2P_S`$, where $`P_S`$ projects orthogonally onto $`S`$. The circuit also supplies the controlled reflection. The algorithm receives $`r`$ and the known predicates and can operate for unknown $`\sigma`$.

## Query bounds

The construction uses $`O(r\log(r+1)/\sigma)`$ expected calls to $`U`$ and $`U^\dagger`$. There are worst-case instances that require $`\Omega(r/\sigma)`$ expected calls, even allowing controlled source queries. The smallest nonzero singular value and the rank both affect exact query cost. At fixed rank the dependence on $`\sigma`$ is tight.

```math
Q_{\mathrm{upper}}=O\!\left(\frac{r\log(r+1)}{\sigma}\right),
\qquad
Q_{\mathrm{lower}}=\Omega\!\left(\frac r\sigma\right).
```

The upper bound counts unsuccessful attempts and the calls that recover the input. It assumes exact reversible source access and ideal known gate and projector operations. The [resource account](science/resources.md) specifies work registers, known basis preparation, and gate-synthesis scope.

## Run the circuit

1. Prepare the alternating state of a known orthonormal basis of the input subspace in $`r`$ program registers. Keep the input data in a separate target register.
2. Use the two projectors and $`U,U^\dagger`$ to amplify the projected source at a guessed singular floor. Use its input and output Gram operators to apply a polynomial to the target. Every component of the alternating state contributes the same product, and the product vanishes on $`S`$.
3. Use the same polynomial circuit with the target term disabled to generate a scalar identity. Combine the two circuits with a coherent selector so the on and off control sectors have the same success amplitude.
4. Measure the work flags. On success, return the control and target. After a failed attempt, forward and inverse signal checks either finish the reflection or restore the original input for another attempt.

[Exact circuit and flags](science/circuit.md) · [Upper bound](science/upper-bound.md) · [Lower bound](science/lower-bound.md)

## Read and reproduce

- [Scientific account](science/README.md) gives the model, construction, proof dependencies, and resource limits.
- [Learning route](learning/README.md) connects Gilyén, Su, Low and Wiebe's singular-value transformation tutorial to the circuit and the lower bound. Follow the [30 milestones](learning/milestones.md) or start with the [rank-two example](learning/anchor-bridge.md).
- [Related work](references/RELATED_WORK.md) credits fixed-point amplification, block encoding, and state-restoring retries, and compares exact coherent access with copy-based programming.
- [Finite verification](verification/README.md) checks the characteristic-polynomial identity, preservation of an external reference during rewinding, and the hard-family geometry.

Run the verifier with Python 3.10 or later from the repository root.

```sh
python3 verification/run_all.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
