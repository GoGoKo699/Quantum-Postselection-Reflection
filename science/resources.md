# Resource account

The ideal algorithm uses the target and one optional control, plus an untouched external reference if supplied by the caller. Its source interface is $`U,U^\dagger`$ with the same action on each call. The known circuits implement coherent membership predicates for $`P_0,\Pi`$ and a basis map for $`P_0`$.

| Resource | Cost or interface |
| --- | --- |
| One source filter at guessed floor $`\tau`$ | $`O(\log(r+1)/\tau)`$ calls to $`U,U^\dagger`$ and the same order of known projector and phase operations |
| One trial | $`O(r)`$ filters or their inverses per block invocation, with a constant expected number of invocations after rewinding |
| Work | $`r`$ program registers and $`O(r)`$ retained signal flags. The basis map, source and predicates have their own work registers. |
| Wedge preparation | One circuit and inverse per block invocation. Prepare coherent permutation codes, assign signs, recover the code from the permuted labels, and apply the known basis map to each label. |
| Classical control | Test the signal-zero flag, alternate directions when unwinding a failed trial, and advance the dyadic scale after 32 complete trials. |

If each source or target register has $`n=\lceil\log_2\dim\mathcal H\rceil`$ qubits, the work for program storage is $`rn`$ qubits. An explicit permutation-code preparation may use $`O(r\log(r+1))`$ temporary bits in addition. Known reversible indexing and erasure can be implemented with ordinary finite gates by ranking and unranking permutations. No input data or singular vectors are loaded by that circuit. Any cost of implementing the known basis transformation, including preparing basis labels and restoring its work, is charged separately.

The coherent projector flags can be computed from known controlled reflections using a Hadamard test done without measuring the flag. Each source filter uses known phase shifts with angles set by the rank and scale. Implementing its inverse reverses the exact same gate sequence. For the target control and the linear combination selectors, the opaque source pairs run in both arms while only known middle operations are selected.

Exactness is stated for ideal known phase gates, coherent predicates, and basis and permutation circuits. A compiled protocol requires a native gate and device-error account. For example, changing only filter phases while keeping each phase operation exactly supported on its declared projector preserves the principal planes and hence the range identity. It can change the probability of reaching a later scale. Errors in the wedge preparation or projector predicates need not preserve the same polynomial and therefore require separate analysis.

The expected bound allows unbounded stopping time. Finite truncation can be used to study execution budgets, while the infinite exact protocol itself carries no fixed upper cap. The [lower bound](lower-bound.md) also treats finite cutoffs. The [verification suite](../verification/README.md) tests finite identities and schedule constants.
