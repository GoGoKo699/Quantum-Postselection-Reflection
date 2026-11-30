# Learning milestones

Fourteen preliminaries connect projected unitary blocks, coherent circuit operations and exact channel behavior. Sixteen research milestones then follow the construction from its first threshold to the joint rank and conditioning bounds. The [source bridge](anchor-bridge.md) supplies the background reading and a complete rank-two example.

## Background and preliminaries

### Projected spaces

#### M01. Orthogonal projectors

How does a known coherent test specify a subspace? Distinguish the projector, the phase flip it defines, and the flag that records a membership test. These are the operations used for both the input and accepted spaces.

[Model](../science/model.md)

#### M02. The accepted block

How do trial vectors become a single linear map? Track preparation and selection as $`A=\Pi U P_0`$. Explain why the accepted columns can lose orthogonality even when the source is unitary.

Builds on M01. [Model](../science/model.md)

#### M03. Rank and conditioning

What does the full-column-rank promise buy? Interpret the smallest singular value as a worst-direction acceptance amplitude on the input space. Explain why full column rank and a known numerical lower bound are different promises.

Builds on M02. [Model](../science/model.md)

#### M04. A map and its two Gram operators

What information is shared by a map and its adjoint products? Relate the two singular-vector bases to the equal positive spectra of the input and output Gram operators. Locate the output kernel.

Builds on M02–M03. [Anchor §3.2](anchor-bridge.md#read-the-relevant-parts-of-the-anchor) · [Circuit](../science/circuit.md)

#### M05. Reflection about a range

What phase action identifies the accepted span on live data? Decompose a target into its range and complement components and track the two signs. Explain why the range determines the operation even if its basis is unknown.

Builds on M01–M04. [Model](../science/model.md)

### Circuit primitives

#### M06. Compressed unitary blocks

How can a unitary represent an operator with norm below one? Compute the matrix element between clean flag states and connect its squared norm to the probability of observing the clean flag.

Builds on M01. [Anchor §3.2, Lemma 19 and Fig. 1](anchor-bridge.md#read-the-relevant-parts-of-the-anchor) · [Circuit](../science/circuit.md)

#### M07. Signed sums of circuit arms

Where does the scale of a block-encoded sum come from? Track preparation and unpreparation of an equal selector. Explain how a known sign or a flag that always fails changes a selected block.

Builds on M06. [Circuit](../science/circuit.md)

#### M08. Products with independent flags

When can circuit composition multiply compressed blocks? Show why a new clean flag for each factor keeps the components outside earlier signal subspaces from re-entering the projected product.

Builds on M06. [Circuit](../science/circuit.md)

#### M09. Antisymmetric input registers

What makes the wedge independent of an unknown change of orthonormal basis? Explain the common determinant phase, the permutation signs, and why the known input basis is sufficient for preparation.

Builds on M02, M04. [Rank-two trial](anchor-bridge.md#a-rank-two-trial) · [Resource account](../science/resources.md)

#### M10. Invariant singular planes

Why do projector phase operations preserve singular directions? Follow one right singular vector to its two-dimensional working space and identify the corresponding space for each other singular value.

Builds on M01, M04. [Anchor §3.2, Lemma 14 and Theorem 17](anchor-bridge.md#read-the-relevant-parts-of-the-anchor)

#### M11. Fixed-point amplification

How does a single phase sequence raise the accepted weight across a whole singular window? Relate phase-sequence length to the chosen threshold and accuracy, and track what remains true below the threshold.

Builds on M10. [Anchor §3.4, Theorems 26 and 27](anchor-bridge.md#read-the-relevant-parts-of-the-anchor) · [Upper bound](../science/upper-bound.md)

### Connecting the primitives

#### M12. Quantum control and a reference

What makes a measurement compatible with controlled action on an entangled input? Identify the common scalar required for the two control values, and connect proportional Kraus maps to their action with an arbitrary untouched reference.

Builds on M05–M07. [Rank-two trial](anchor-bridge.md#a-rank-two-trial) · [Model](../science/model.md)

#### M13. Expected queries and stopped runs

How do random stopping and a query cutoff describe the same circuit experiment? Distinguish expected source calls, the probability of completion by a cutoff, and the resources spent on each attempt.

Builds on M06, M12. [Upper bound](../science/upper-bound.md) · [Lower bound](../science/lower-bound.md)

#### M14. The operational contract

What is supplied and what must the circuit deliver? Put together the known input and output tests, reversible source, unknown positive singular floor, independent live target, and exact controlled operation with an external reference.

Builds on M01–M13. [Model](../science/model.md) · [Resource account](../science/resources.md)

## Narrative and innovation

### Constructing the exact block

#### M15. Filtering a guessed singular window

Which part of a trial depends on the threshold guess? Explain why the Gram spectra change while the singular vectors stay fixed, and why good guesses give a uniform lower bound on every amplified weight.

Builds on M10–M11, M14. [Upper bound](../science/upper-bound.md)

#### M16. Coherent tests of Gram operators

How does a projector flag turn a known conjugated reflection into a Gram block? Follow the compute, reflect, and uncompute operations on the input and output spaces. Identify the ordinary forward and inverse source calls.

Builds on M04, M06, M15. [Circuit](../science/circuit.md)

#### M17. Subtracting the target operator

How can one program register supply a factor of a target polynomial? Combine the two signed identity-minus-Gram blocks with equal selector weights to obtain $`Y_j-X`$. Explain how its registers and flags are allocated.

Builds on M07, M16. [Circuit](../science/circuit.md)

#### M18. One product for all program permutations

What makes multiplication over the program registers basis independent? Resolve the wedge into eigenbasis permutations and compare the induced factors for two permutations. Explain why the known wedge can be unprepared after compression.

Builds on M08–M09, M17. [Rank-two trial](anchor-bridge.md#a-rank-two-trial) · [Circuit](../science/circuit.md)

#### M19. Exact support from a characteristic polynomial

Why does evaluating a polynomial produce an exact complement filter? Show that each positive eigenvalue of the output Gram operator is a root, while the polynomial’s value at zero is the product of the program weights.

Builds on M04, M18. [Circuit](../science/circuit.md)

#### M20. Trials with zero weights

Why can a filtered rank loss be harmless? Use the zero constant term and the roots at all positive eigenvalues to show that the accepting block vanishes. Relate the absence of a successful flag to the unknown true span.

Builds on M15, M19. [Circuit](../science/circuit.md) · [Upper bound](../science/upper-bound.md)

#### M21. Matching the controlled arms

How does the circuit apply a phase only when the control is active? Derive the common scalar of the identity and reflection blocks. Check its action on a control superposition correlated with the target and reference.

Builds on M07, M12, M19–M20. [Rank-two trial](anchor-bridge.md#a-rank-two-trial) · [Circuit](../science/circuit.md)

### Completing a trial

#### M22. Restoring an input after a failed signal test

How does the inverse circuit recover the intact input? Follow the two signal subspaces and the alternating inverse and forward tests. Identify the two terminal operations and why neither test learns about the live quantum state.

Builds on M12–M13, M21. [Upper bound](../science/upper-bound.md)

#### M23. Summing the unknown-floor schedule

How can the circuit start without a numerical floor and still have finite expected cost? Relate the first good dyadic scale to the true singular floor and compare the growing costs after that scale with the declining reach probabilities.

Builds on M13, M15, M20–M22. [Upper bound](../science/upper-bound.md)

#### M24. The complete circuit ledger

Where do the factors of rank, logarithmic rank and inverse singular value enter the upper bound? Trace their origins through the product length, fixed-point precision and scale schedule, then account separately for work registers, flags and known preparation.

Builds on M09, M16–M18, M23. [Upper bound](../science/upper-bound.md) · [Resource account](../science/resources.md)

### Establishing the lower bound

#### M25. Oracle families with a common limit

How can different accepted subspaces come from arbitrarily close unitary sources? Relate the hidden rotation alternatives to their ranges and singular values. Identify where different target operations become indistinguishable at the source.

Builds on M02–M05, M14. [Lower bound](../science/lower-bound.md)

#### M26. The exact early-success map

Why does a cutoff give a scalar multiple of the exact channel? View early and late transcripts as completely positive contributions. Explain how the rank-one Choi support constrains every early-success contribution.

Builds on M12–M13, M25. [Lower bound](../science/lower-bound.md)

#### M27. Polynomial constraints from collisions

How does finite query count limit variation with rotation angles? Follow the polynomial degree through the truncated experiment and show how colliding queries impose zeros on the early-success probability.

Builds on M25–M26. [Lower bound](../science/lower-bound.md)

#### M28. A joint rank and conditioning cost

Why does shrinking the angles together force slow early success? Connect the order of the diagonal zero to rank, then use the derivative bound and the expected-query cutoff to recover the inverse-singular-value factor.

Builds on M13, M27. [Lower bound](../science/lower-bound.md)

### Putting the bounds together

#### M29. Exact and fixed-accuracy access

Which resource law changes when the output must be exact? Compare with fixed-accuracy singular-value filtering at a supplied threshold, and explain which parts of the comparison depend on the stopping and access models.

Builds on M11, M24, M28. [Anchor §3.4](anchor-bridge.md#read-the-relevant-parts-of-the-anchor) · [Related work](../references/RELATED_WORK.md)

#### M30. The scope of the query law

How do the constructive and converse results fit together? Explain the logarithmic rank gap, the uniformity over the promised source family, the preservation of the live target, and the costs outside the source-query count. Locate the finite checks and distinguish their evidence from the proof.

Builds on M14–M29. [Model](../science/model.md) · [Resource account](../science/resources.md) · [Finite checks](../verification/README.md)
