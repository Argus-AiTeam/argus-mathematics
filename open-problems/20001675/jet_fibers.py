"""Exact replay of connected arbitrary-depth endpoint-jet obstructions.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""

import json
from functools import lru_cache
from pathlib import Path
import sympy as sp
from exponential_fibers import integer_terms
from joint_refinement import ONE, add, canonical, scale


ROOT = Path(__file__).resolve().parent
X, Y = sp.symbols("x y")
K = Y - 1 + X * Y**2
TK = ((0, 0, -1), (0, 1, 1), (1, 2, 1))
XY = ((1, 1, 1),)
TX = ((1, 0, 1),)


def times(left, right, degree, axis=0):
    terms = {}
    for i, j, c in left:
        for h, ell, coefficient in right:
            powers = i + h, j + ell
            if powers[axis] <= degree:
                terms[powers] = terms.get(powers, 0) + c * coefficient
    return canonical(terms)


def divide_y(terms):
    if any(j < 1 for i, j, coefficient in terms):
        raise ArithmeticError("The parent-count numerator is not divisible by y")
    return scale(terms, dy=-1)


def forest_order(n, edges, root):
    if n < 1 or not 0 <= root < n:
        raise ValueError("Expected a nonempty rooted forest")
    neighbors = [[] for _ in range(n)]
    seen_edges = set()
    for u, v in edges:
        edge = tuple(sorted((u, v)))
        if not 0 <= u < n or not 0 <= v < n or u == v or edge in seen_edges:
            raise ValueError("Expected an ordinary-simple graph")
        seen_edges.add(edge)
        neighbors[u].append(v)
        neighbors[v].append(u)
    parents = [None] * n
    order, components = [], []
    for start in (root, *range(n)):
        if parents[start] is not None:
            continue
        components.append(start)
        parents[start] = -1
        pending = [start]
        while pending:
            vertex = pending.pop()
            order.append(vertex)
            for child in neighbors[vertex]:
                if child == parents[vertex]:
                    continue
                if parents[child] is not None:
                    raise ValueError("Expected an acyclic graph")
                parents[child] = vertex
                pending.append(child)
    return neighbors, parents, order, components


def graph_states(n, edges, root, degree, axis=0, endpoint=0):
    neighbors, parents, order, components = forest_order(n, edges, root)
    multiply = lambda a, b: times(a, b, degree, axis)
    xy = XY if axis == 0 else add(scale(TX, endpoint), XY)
    kernel = TK if axis == 0 else integer_terms(
        sp.Poly(K.subs(Y, endpoint + Y).expand(), X, Y)
    )
    singleton = add(ONE, xy)
    states = {}
    for vertex in reversed(order):
        children = [states[w] for w in neighbors[vertex] if parents[w] == vertex]
        if axis == 0:
            excluded_product, deleted = ONE, ONE
            for c, d, e in children:
                excluded_product = multiply(
                    excluded_product, add(c, scale(multiply(xy, e), -1))
                )
                deleted = multiply(deleted, c)
            c = add(
                excluded_product,
                divide_y(add(deleted, scale(excluded_product, -1))),
                multiply(xy, excluded_product),
            )
            states[vertex] = c, deleted, excluded_product
        else:
            c, d, e = singleton, ONE, ONE
            for child_c, child_d, child_e in children:
                c, d, e = (
                    add(multiply(c, child_c),
                        scale(multiply(TX, multiply(kernel, multiply(e, child_e))), -1)),
                    multiply(d, child_c),
                    multiply(e, add(child_c, scale(multiply(xy, child_e), -1))),
                )
            states[vertex] = c, d, e
    c, d, e = states[root]
    for other in components[1:]:
        factor = states[other][0]
        c, d, e = multiply(c, factor), multiply(d, factor), multiply(e, factor)
    return c, d, e


@lru_cache(None)
def reviewed_pieces():
    pieces = json.loads((ROOT / "joint_certificate.json").read_text())["pieces"]
    if len(pieces) != 2 or any(p["n"] != 33 or p["root"] != 0 for p in pieces):
        raise ValueError("The reviewed seed certificate has an unexpected interface")
    return pieces


def structure(n, edges, root):
    neighbors, parents, order, components = forest_order(n, edges, root)
    if len(components) != 1 or len(edges) != n - 1:
        raise ArithmeticError("The constructed graph is not a connected tree")
    return {
        "n": n, "edge_count": len(edges), "components": 1,
        "root_degree": len(neighbors[root]),
        "maximum_degree": max(map(len, neighbors)),
    }


def coefficient(terms, degree):
    return sp.expand(sum(c * Y**j for i, j, c in terms if i == degree))


def remove_vertices(n, edges, removed, root=0):
    if root in removed:
        raise ValueError("This leaf sample must retain its root")
    labels = {v: i for i, v in enumerate(v for v in range(n) if v not in removed)}
    return len(labels), tuple(
        (labels[u], labels[v]) for u, v in edges if u in labels and v in labels
    ), labels[root]
