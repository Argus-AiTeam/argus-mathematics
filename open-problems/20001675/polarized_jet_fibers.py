"""Exact replay of quadratic-cost degree-five endpoint-jet obstructions.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""

from functools import lru_cache
import sympy as sp
from exponential_fibers import marker_graph
from jet_fibers import reviewed_pieces
from joint_refinement import attach_piece


def switch_order(r):
    if not isinstance(r, int) or r < 1:
        raise ValueError("Expected a positive integer endpoint depth")
    q = 1 << (r.bit_length() - 1)
    n, remainder = divmod(98 * q * (3 * r - 2 * q) + 1, 3)
    if remainder:
        raise ArithmeticError("The closed switch order is not an integer")
    return n


@lru_cache(None)
def switch(r, bit):
    switch_order(r)
    if bit not in (0, 1):
        raise ValueError("Expected a binary switch")
    if r == 1:
        piece = reviewed_pieces()[bit]
        return piece["n"], tuple(tuple(edge) for edge in piece["edges"]), piece["root"]
    a, b = r // 2, (r + 1) // 2
    n, edges = 1, ()
    for ai, bi in ((0, bit), (1, 1 - bit)):
        an, ae, ar = switch(a, ai)
        bn, be, br = switch(b, bi)
        attachment = n + ar
        edges += tuple((u + n, v + n) for u, v in ae) + ((0, attachment),)
        n += an
        n, edges = attach_piece(n, edges, attachment, bn, be, br)
    return n, tuple(sorted(tuple(sorted(edge)) for edge in edges)), 0


def family(r, word, marker):
    if not word or any(bit not in (0, 1) for bit in word):
        raise ValueError("Expected a nonempty binary word")
    n = len(word) + 2
    edges = tuple((i, i + 1) for i in range(len(word) + 1))
    for vertex, bit in enumerate(word, 1):
        pn, pe, pr = switch(r, bit)
        n, edges = attach_piece(n, edges, vertex, pn, pe, pr)
    return marker_graph(n, edges, marker)


def typed_function(value):
    if value["domain"] != "QQ":
        raise ValueError("Unexpected Jacobian rational-function domain")
    variables = tuple(sp.Symbol(name) for name in value["variables"])

    def sparse(poly):
        return sum(
            sp.Rational(term["coefficient"]["num"], term["coefficient"]["den"])
            * sp.prod(v**p for v, p in zip(variables, term["exponents"], strict=True))
            for term in poly["terms"]
        )

    denominator = sparse(value["denominator"])
    if denominator == 0:
        raise ArithmeticError("A typed Jacobian denominator is zero")
    return sp.cancel(sparse(value["numerator"]) / denominator)
