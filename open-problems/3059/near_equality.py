"""Exact F5 tests for the proposed permanent-rank-five sparsity theorem.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""

from torus import validate_matrix


def ryser_permanent(matrix: list[list[int]]) -> int:
    validate_matrix(matrix)
    n = len(matrix)
    result = 0
    for mask in range(1, 1 << n):
        value = 1
        for row in matrix:
            value *= sum(entry for j, entry in enumerate(row) if mask >> j & 1)
        result += (-1) ** (n - mask.bit_count()) * value
    return result % 5
