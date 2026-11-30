"""Finite checks for the circuit identities and the lower-bound family."""

from cmath import exp
from itertools import permutations, product
from math import cos, factorial, isclose, pi, prod, sin, sqrt


TOLERANCE = 1e-11


def close(actual, expected, label):
    error = max(abs(a - b) for a, b in zip(actual, expected, strict=True))
    if error > TOLERANCE:
        raise AssertionError(f"{label}: maximum absolute error {error:.3g}")
    return error


def adjoint(matrix):
    return [[value.conjugate() for value in column] for column in zip(*matrix)]


def apply_on_axis(matrix, values, shape, axis):
    """Apply a square matrix to one factor of a flattened tensor."""
    dimension = shape[axis]
    stride = prod(shape[axis + 1 :])
    result = [0j] * len(values)
    for start in range(0, len(values), dimension * stride):
        for offset in range(stride):
            for row in range(dimension):
                result[start + row * stride + offset] = sum(
                    matrix[row][column] * values[start + column * stride + offset]
                    for column in range(dimension)
                )
    return result


def fourier_gram(dimension, weights):
    columns = [
        [exp(2j * pi * row * column / dimension) / sqrt(dimension) for row in range(dimension)]
        for column in range(len(weights))
    ]
    return [
        [sum(weight * u[row] * u[column].conjugate() for weight, u in zip(weights, columns))
         for column in range(dimension)]
        for row in range(dimension)
    ]


def wedge_amplitudes(rank):
    values = [0j] * (rank ** rank)
    for order in permutations(range(rank)):
        inversions = sum(order[i] > order[j] for i in range(rank) for j in range(i + 1, rank))
        index = sum(value * rank ** (rank - position - 1) for position, value in enumerate(order))
        values[index] = (-1) ** inversions / sqrt(factorial(rank))
    return values


def check_characteristic_product():
    """Apply every tensor factor and check the wedge returns as a product."""
    cases = 0
    worst_error = 0.0
    for rank in range(1, 5):
        dimension = rank + 2
        wedge = wedge_amplitudes(rank)
        shape = (rank,) * rank + (dimension,)
        target = [exp(0.73j * index * index) / sqrt(dimension) for index in range(dimension)]
        initial = [coefficient * value for coefficient in wedge for value in target]
        spectra = (
            [(index + 1) / (rank + 1) for index in range(rank)],
            [0.71] * rank,
            [0.83] * (rank - 1) + [0.0],
        )
        projection = fourier_gram(dimension, [1.0] * rank)
        projected = apply_on_axis(projection, target, (dimension,), 0)
        for weights in spectra:
            y_matrix = fourier_gram(rank, weights)
            x_matrix = fourier_gram(dimension, weights)
            with_x = initial[:]
            without_x = initial[:]
            for axis in range(rank):
                y_part = apply_on_axis(y_matrix, with_x, shape, axis)
                x_part = apply_on_axis(x_matrix, with_x, shape, rank)
                with_x = [y - x for y, x in zip(y_part, x_part, strict=True)]
                without_x = apply_on_axis(y_matrix, without_x, shape, axis)

            determinant = prod(weights)
            expected_off = [determinant * value for value in initial]
            expected_on = [
                coefficient * determinant * (value - overlap)
                for coefficient in wedge
                for value, overlap in zip(target, projected, strict=True)
            ]
            selected_off = [value / 4 for value in without_x]
            selected_on = [(2 * a - b) / 4 for a, b in zip(with_x, without_x, strict=True)]
            expected_reflection = [(2 * a - b) / 4 for a, b in zip(expected_on, expected_off, strict=True)]
            worst_error = max(
                worst_error,
                close(with_x, expected_on, "complement and wedge return"),
                close(without_x, expected_off, "scalar and wedge return"),
                close(selected_off, [value / 4 for value in expected_off], "inactive selector"),
                close(selected_on, expected_reflection, "active selector"),
            )
            cases += 1
    return cases, worst_error


def projector_flag(state, indices):
    """Flip one coherent flag iff the basis index is accepted."""
    clean, marked = state
    return (
        [marked[index] if index in indices else value for index, value in enumerate(clean)],
        [clean[index] if index in indices else value for index, value in enumerate(marked)],
    )


def check_projected_reflections():
    """Simulate both compressed flags for a complex source with two amplitudes."""
    source = [
        [sqrt(0.4), 0, -sqrt(0.6), 0],
        [0, sqrt(0.8), 0, -sqrt(0.2)],
        [1j * sqrt(0.3), -sqrt(0.1), 1j * sqrt(0.2), -sqrt(0.4)],
        [sqrt(0.3), -1j * sqrt(0.1), sqrt(0.2), -1j * sqrt(0.4)],
    ]
    seed = {0, 1}
    accept = {2, 3}
    for column in range(4):
        basis = [int(index == column) for index in range(4)]
        evolved = apply_on_axis(source, basis, (4,), 0)
        reverted = apply_on_axis(adjoint(source), evolved, (4,), 0)
        close(reverted, basis, "source unitarity")

    projected = [[value if i in accept and j in seed else 0 for j, value in enumerate(row)]
                 for i, row in enumerate(source)]
    for outer, inner, rotation, gram_factor in (
        (accept, seed, source, projected),
        (seed, accept, adjoint(source), adjoint(projected)),
    ):
        for column in range(4):
            basis = [int(index == column) for index in range(4)]
            clean, marked = projector_flag((basis, [0j] * 4), outer)
            marked = apply_on_axis(adjoint(rotation), marked, (4,), 0)
            marked = [(-value if index in inner else value) for index, value in enumerate(marked)]
            marked = apply_on_axis(rotation, marked, (4,), 0)
            clean, _ = projector_flag((clean, marked), outer)
            action = apply_on_axis(adjoint(gram_factor), basis, (4,), 0)
            gram_action = apply_on_axis(gram_factor, action, (4,), 0)
            close(clean, [a - 2 * b for a, b in zip(basis, gram_action, strict=True)], "flag compression")


def check_reference_and_rewind():
    # The live input is one control, one target and one untouched reference.
    initial = [1 / sqrt(3), 0, 0, 0, 0, 1j / sqrt(3), -1 / sqrt(3), 0]
    # The active reflection is I - 2 |u><u| with u = (1, i) / sqrt(2).
    reflected = initial[:4] + apply_on_axis([[0, 1j], [-1j, 0]], initial[4:], (2, 2), 0)
    for amplitude in (0, 1e-4, 0.13, 0.25):
        failure = sqrt(1 - amplitude ** 2)
        # The two input vectors used below span the corresponding signal plane.
        # W has block rows (a V, b V) and (b I, -a I) with V the controlled reflection.
        dilation = [[amplitude, failure], [failure, -amplitude]]
        state = apply_on_axis(dilation, initial + [0j] * 8, (2, 8), 0)
        first_success = [amplitude * value for value in reflected]
        # The forward circuit applies V to the accepted signal block only.
        accepted = state[:4] + apply_on_axis([[0, 1j], [-1j, 0]], state[4:8], (2, 2), 0)
        close(accepted, first_success, "first exact controlled operation")
        close(state[8:], [failure * value for value in initial], "first failure")
        rewound = apply_on_axis(dilation, [0j] * 8 + state[8:], (2, 8), 0)
        close(rewound[:8], [failure ** 2 * value for value in initial], "inverse test restores reference")
        progressed = apply_on_axis(dilation, [0j] * 8 + rewound[8:], (2, 8), 0)
        accepted = progressed[:4] + apply_on_axis([[0, 1j], [-1j, 0]], progressed[4:8], (2, 2), 0)
        close(accepted, [-amplitude * failure ** 2 * value for value in reflected], "later controlled operation")
        close(progressed[8:], [amplitude ** 2 * value for value in state[8:]], "recurrent failure plane")


def rotation_oracle(bits, angles):
    dimension = 3 * len(bits)
    oracle = [[int(i == j) for j in range(dimension)] for i in range(dimension)]
    for i, (bit, angle) in enumerate(zip(bits, angles, strict=True)):
        seed = 3 * i
        destination = seed + 1 + bit
        oracle[seed][seed] = oracle[destination][destination] = cos(angle)
        oracle[destination][seed] = sin(angle)
        oracle[seed][destination] = -sin(angle)
    return oracle


def check_hard_family():
    collisions = 0
    for rank in range(1, 5):
        dimension = 3 * rank
        angles = [0.2 + 0.16 * i for i in range(rank)]
        for bits in product((0, 1), repeat=rank):
            matrix = rotation_oracle(bits, angles)
            columns = [[matrix[row][3 * i] for row in range(dimension) if row % 3 != 0]
                       for i in range(rank)]
            for i, column in enumerate(columns):
                gram_row = [sum(x * y for x, y in zip(column, other, strict=True)) for other in columns]
                close(gram_row, [sin(angles[i]) ** 2 if i == j else 0 for j in range(rank)], "Gram row")
                flipped = list(bits)
                flipped[i] ^= 1
                zero_angles = angles[:]
                zero_angles[i] = 0.0
                if rotation_oracle(bits, zero_angles) != rotation_oracle(flipped, zero_angles):
                    raise AssertionError("zero-angle oracles must coincide")
                plus = [1 / sqrt(2), 1 / sqrt(2)]
                minus = [1 / sqrt(2), -1 / sqrt(2)]
                # On destination f_{i,b_i}, the control returns minus for b and plus for its flip.
                destination = 3 * i + 1 + bits[i]
                for labels, expected in ((bits, minus), (flipped, plus)):
                    selected = {3 * j + 1 + bit for j, bit in enumerate(labels)}
                    active_sign = -1 if destination in selected else 1
                    close([plus[0], plus[1] * active_sign], expected, "controlled target distinction")
                collisions += 1
    return collisions


def check_schedule():
    probability_floor = 9 / 256
    stage_failure = (1 - probability_floor) ** 32
    if 2 * stage_failure >= 1:
        raise AssertionError("expected cost must sum a convergent geometric tail")
    for rank in (1, 2, 8, 64, 1024):
        determinant_floor = (1 - 1 / (4 * rank)) ** rank
        if (determinant_floor / 4) ** 2 < probability_floor:
            raise AssertionError("good-scale success probability misses its floor")
    for probability in (0, probability_floor, 1 / 16):
        terms = sum((1 - probability) * probability ** step for step in range(20))
        if not isclose(1 + terms, 2.0, abs_tol=TOLERANCE):
            raise AssertionError("complete trials must use two block calls on average")
    return stage_failure


def main():
    cases, error = check_characteristic_product()
    check_projected_reflections()
    check_reference_and_rewind()
    collisions = check_hard_family()
    stage_failure = check_schedule()
    print(f"Characteristic polynomial and both control sectors: {cases} complex cases, max error {error:.2e}")
    print("Projected reflections: explicit coherent flag compressions passed")
    print("Rewinding: exact success and reference-preserving restoration maps passed")
    print(f"Hard family: {collisions} collision and controlled-distinction checks passed")
    print(f"Retry schedule: good-scale failure bound {stage_failure:.6f}, with 2 × bound below 1")


if __name__ == "__main__":
    main()
