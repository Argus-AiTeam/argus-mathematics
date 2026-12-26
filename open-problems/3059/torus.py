"""Exact F5 torus-remainder calculation with independent exhaustive replay.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""



Matrix = list[list[int]]
Polynomial = dict[int, int]


def validate_matrix(matrix: Matrix) -> None:
    n = len(matrix)
    if not 1 <= n <= 10:
        raise ValueError("the exact checker accepts dimensions one through ten")
    if any(len(row) != n for row in matrix):
        raise ValueError("matrix must be square")
    if any(type(value) is not int or not 0 <= value < 5
           for row in matrix for value in row):
        raise ValueError("entries must be integer canonical residues modulo five")


def determinant(matrix: Matrix) -> int:
    validate_matrix(matrix)
    work = [row[:] for row in matrix]
    result = 1
    for column in range(len(work)):
        pivot = next((i for i in range(column, len(work))
                      if work[i][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            result = -result
        value = work[column][column]
        result = result * value % 5
        inverse = pow(value, -1, 5)
        for i in range(column + 1, len(work)):
            factor = work[i][column] * inverse % 5
            for j in range(column, len(work)):
                work[i][j] = (work[i][j] - factor * work[column][j]) % 5
    return result % 5


def remainder(matrix: Matrix, *, truncate: bool = False) -> Polynomial:
    validate_matrix(matrix)
    coefficients = {0: 1}
    for row in matrix:
        updated: Polynomial = {}
        for monomial, coefficient in coefficients.items():
            for j, entry in enumerate(row):
                if not entry:
                    continue
                shift = 1 << (2 * j)
                exponent = (monomial >> (2 * j)) & 3
                if exponent == 3:
                    if truncate:
                        continue
                    target = monomial - 3 * shift
                else:
                    target = monomial + shift
                updated[target] = (updated.get(target, 0) +
                                   coefficient * entry) % 5
        coefficients = {key: value for key, value in updated.items() if value}
    return coefficients


def row_product(matrix: Matrix, x: list[int]) -> int:
    value = 1
    for row in matrix:
        value = value * sum(a * b for a, b in zip(row, x)) % 5
    return value
