# Finite verification

Run the checks from the repository root with Python 3.10 or later. They use only the Python standard library.

```sh
python3 verification/run_all.py
```

- The characteristic-polynomial check applies the tensor product one factor at a time to an explicit antisymmetric program. It uses complex Fourier eigenbases and includes repeated weights and weights that vanish at a guessed filter scale. It checks that the program returns and that both control sectors have the same scalar.
- The flag and rewind checks simulate both compressed projector reflections and the forward and inverse tests on an input entangled with a reference. They check the maps for immediate success, exact restoration and another forward success after rewinding.
- The hard-family check compares complete source matrices at each zero-angle collision. It also checks the projected Gram matrix and the orthogonal control outputs of the two target reflections.
- The retry check evaluates the good-scale success bound and the geometric tail used in the expected query count.

The calculations use floating-point complex arithmetic and an absolute comparison tolerance of $`10^{-11}`$. The finite cases check the stated algebra and schedule constants. The general guarantees come from the [upper bound](../science/upper-bound.md) and [lower bound](../science/lower-bound.md).
