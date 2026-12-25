"""Replay the exact algebra behind exponential joint-invariant fibers.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""

import sympy as sp


X, Y = sp.symbols("x y")


def polynomial(terms):
    return sp.Poly(sum(c * X**i * Y**j for i, j, c in terms), X, Y, domain=sp.QQ)


def integer_terms(poly):
    result = []
    for (i, j), coefficient in sorted(poly.terms()):
        if not coefficient:
            continue
        if coefficient.q != 1:
            raise ArithmeticError("Expected an integer polynomial")
        result.append((i, j, int(coefficient)))
    return tuple(result)


def marker_graph(n, edges, marker):
    if marker == "path":
        new_edges = ((0, n), (n, n + 1))
    elif marker == "leaves":
        new_edges = ((0, n), (0, n + 1))
    else:
        raise ValueError("Unknown marker")
    return n + 2, tuple(edges) + new_edges
