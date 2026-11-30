# Scientific account

| Start with | Question |
| --- | --- |
| [Model](model.md) | What access is supplied, what gets reflected, and which quantum correlations must survive? |
| [Circuit](circuit.md) | Which states, gates, flags, and measurements implement one trial? |
| [Upper bound](upper-bound.md) | Why does an alternating input state give an exact projector polynomial and a finite expected cost? |
| [Lower bound](lower-bound.md) | Why must exact completion probabilities vanish when distinct oracle instances collide? |
| [Resources](resources.md) | What is charged beyond the query count, and where does gate synthesis enter? |
| [Related work](../references/RELATED_WORK.md) | Which circuit ingredients are inherited and how do the access models compare? |

A single usable trial requires a common scalar in both control sectors. The polynomial evaluated on the target supplies the complement projector times that scalar. Evaluating the same product with the target term disabled supplies the scalar identity. This is what lets a coherent control survive the success measurement.

The proofs work at finite rank and finite dimension. The upper estimate is uniform in the unknown positive floor, and the converse varies the source over a family with fixed known projectors. The resulting joint bound leaves a logarithmic gap in rank. [Learning bridge](../learning/anchor-bridge.md) · [Finite checks](../verification/README.md)
