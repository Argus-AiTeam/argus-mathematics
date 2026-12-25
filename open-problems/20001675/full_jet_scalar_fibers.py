"""Exact delta replay for all-depth fixed-path coefficient decoding.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""

import json
from functools import lru_cache
import sympy as sp
from exponential_fibers import polynomial
from jet_fibers import ROOT, X, Y, reviewed_pieces, times
from joint_refinement import ONE, add, scale
from polarized_jet_fibers import switch_order


def coefficients_poly(values):
    return sp.Poly(sum(sp.Rational(value) * X**i for i, value in enumerate(values)), X)


def jet_coefficient(terms, degree):
    return sp.Poly(sum(value * X**i for i, j, value in terms if j == degree), X)


@lru_cache(None)
def reviewed_scalar():
    return json.loads((ROOT / "scalar_fibers.json").read_text())


@lru_cache(None)
def matching_states(depth):
    switch_order(depth)
    if depth == 1:
        piece = reviewed_pieces()[0]
        return tuple(
            sp.Poly(polynomial(piece[key]).as_expr().subs(Y, 0), X)
            for key in ("refinement_xy", "deleted_refinement_xy")
        )
    ac, ad = matching_states(depth // 2)
    bc, bd = matching_states((depth + 1) // 2)
    child = ad * bc + (ac - ad) * bd
    return child * (child + sp.Poly(2 * X, X) * ad * bd), child * child


@lru_cache(None)
def endpoint_gap(depth):
    switch_order(depth)
    if depth == 1:
        return coefficients_poly(reviewed_scalar()["endpoint_gap_derivative_x"])
    a, b = depth // 2, (depth + 1) // 2
    ac, ad = matching_states(a)
    bc, bd = matching_states(b)
    return -endpoint_gap(a) * endpoint_gap(b) * (ac - ad) * (bc - bd)


def scalar_jet(states, word, depth):
    multiply = lambda left, right: times(left, right, depth, axis=1)
    o, e = ONE, ONE
    for bit in reversed(word):
        c_i, d_i, e_i = states[bit]
        o_i = add(c_i, scale(e_i, -1, dx=1, dy=1))
        o, e = (
            add(multiply(o_i, o), multiply(scale(d_i, dx=1), e)),
            multiply(e_i, o),
        )
    row_a = ((0, 0, 1), (1, 0, 2), (1, 1, 1), (2, 1, 1))
    row_b = ((1, 0, 1), (2, 0, 1), (2, 1, 1))
    return add(multiply(row_a, o), multiply(row_b, e))


def insertion_polynomials(depth, length):
    c, d = matching_states(depth)
    one, x = sp.Poly(1, X), sp.Poly(X, X)
    suffixes = [(one, one)]
    for _ in range(length):
        u, v = suffixes[-1]
        suffixes.append((c * u + x * d * v, d * u))
    prefix = sp.Poly(1 + 2 * X, X), sp.Poly(X + X**2, X)
    result = []
    gamma = endpoint_gap(depth)
    for site in range(length):
        u, v = suffixes[length - site - 1]
        a, b = prefix
        result.append(gamma * (a * (u + x * v) + b * u))
        prefix = a * c + b * d, a * x * d
    return tuple(result)


def decoder_system(basis):
    degree = max(poly.degree() for poly in basis)
    matrix = sp.Matrix(degree + 1, len(basis), lambda i, j: basis[j].nth(i))
    _, powers = matrix.T.rref()
    if len(powers) != len(basis):
        raise ArithmeticError("The new coefficient-decoding polynomial basis is dependent")
    inverse = matrix.extract(powers, range(len(basis))).inv()
    return powers, inverse


def decode_coefficient(observed, reference, basis, powers, inverse):
    target = reference - observed
    solution = inverse * sp.Matrix([target.nth(power) for power in powers])
    if any(value not in (0, 1) for value in solution):
        raise ValueError("The coefficient is not encoded by a binary word in this family")
    reconstructed = sum(
        (basis[i] * value for i, value in enumerate(solution)), sp.Poly(0, X)
    )
    if target != reconstructed:
        raise ValueError("The pivot solution does not reconstruct the entire input coefficient")
    return tuple(int(value) for value in solution)
