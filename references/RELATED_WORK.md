# Related work

The [bibliography](references.bib) collects the external sources in BibTeX.

## Fixed-point amplification and singular-value methods

Yoder, Low, and Chuang give a fixed-point sequence that amplifies each accepted component given a lower bound on its initial amplitude. The upper bound applies this sequence in the principal planes of the input and acceptance subspaces. That step improves the trial's success probability. Exact range selection comes from evaluating a characteristic polynomial with the known input wedge. [Fixed-point quantum search with an optimal number of queries](https://arxiv.org/abs/1409.3305) · [Upper bound](../science/upper-bound.md)

Gilyén, Su, Low, and Wiebe give projected-unitary encodings, singular-value threshold transformations and tools for composing encoded operators. The known-floor approximation provides a useful baseline. Set the amplified projection failure at most $`(\epsilon/2)^2`$ for every input singular direction using a supplied lower bound $`\gamma>0`$. The amplified input subspace has largest principal-angle sine at most $`\epsilon/2`$ relative to the true range. Conjugating the known controlled input reflection by that amplified unitary then gives a controlled range reflection within half-diamond error $`\epsilon`$ in $`O(\gamma^{-1}\log(1/\epsilon))`$ queries, independent of rank. The query lower bound here concerns exact synthesis and exposes the rank dependence in that setting. [Quantum singular value transformation and beyond, Sections 3.4–3.5](https://arxiv.org/abs/1806.01838) · [Query lower bound](../science/lower-bound.md)

## Controlled retries

Guerreschi analyzes how different success amplitudes in the control sectors distort a controlled repeat-until-success operation. In this circuit the same scalar multiplies the identity and reflection sectors before the first flag measurement. The rewind restores the entire signal input, including its reference, when a trial ends without applying the reflection. [Repeat-until-success circuits with fixed-point oblivious amplitude amplification](https://doi.org/10.1103/PhysRevA.99.022306) · [Circuit](../science/circuit.md)

## Reflection access models

| Work | Supplied input and result |
| --- | --- |
| Quantum Simplex Estimation | A reversible source, a known acceptance projector and a rank-one seed. Its exact conditional reflection uses $`O(1/s)`$ expected calls at acceptance mass $`s`$. At rank one the range circuit here uses $`O(1/\sqrt{s})`$ since $`\sigma=\sqrt{s}`$. [Conditional reflections and restoration proof](https://github.com/GoGoKo699/Quantum-Simplex-Estimation/blob/d236b5ec116c0bae897f9607d374925d1d5555c8/science/conditional-reflection.md) |
| Schoute, Grinko, Subasi, and Volkoff | Copies of an unknown pure state program an approximate reflection. Their results use specimen count and processor architecture. [Quantum Programmable Reflections](https://arxiv.org/abs/2411.03648v2) |
| Collective Quantum Programming | Independent specimens of a flat-rank state program approximate ordinary reflection channels on a batch. The single-target $`\Theta(r^2/\epsilon)`$ bound is in specimens. [Reflection batch and sample bounds](https://github.com/GoGoKo699/Collective-Quantum-Programming/blob/eb4df5561b532bfcfbdb70adc715b0b9130fe393/README.md) |
| Hillery, Bužek, and Ziman | A supplied program state encodes an operation and a measurement heralds its application. The program interface directly supplies operation-dependent amplitudes. [Probabilistic implementation of universal quantum processors](https://arxiv.org/abs/quant-ph/0106088) |

Here the program registers start in a known state of the input subspace. Source calls supply the information about the unknown output range, and the query count includes both accepted and restored trials. [Source model](../science/model.md)

## Polynomial lower bounds

The quantum polynomial method bounds the degree of a truncated experiment in terms of its query budget. The cutoff map here is applied to a family of rotation oracles. On a zero-angle coordinate plane two oracles coincide, and the associated ideal channels differ. Exactness forces a zero of the cutoff probability on each such plane. Along the equal-angle line, Bernstein's inequality converts the resulting multiplicity into the joint dependence on rank and smallest singular value. [Quantum Lower Bounds by Polynomials](https://arxiv.org/abs/quant-ph/9802049) · [On Bernstein's inequality for polynomials](https://arxiv.org/abs/1903.10801)
