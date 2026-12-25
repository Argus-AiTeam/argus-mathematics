"""Find and replay rooted forest refinements invisible to both endpoint slices.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""

from math import comb


def canonical(terms):
    return tuple(sorted((i, j, c) for (i, j), c in terms.items() if c))


def add(*polynomials):
    terms = {}
    for polynomial in polynomials:
        for i, j, c in polynomial:
            terms[i, j] = terms.get((i, j), 0) + c
    return canonical(terms)


def scale(polynomial, coefficient=1, dx=0, dy=0):
    return tuple((i + dx, j + dy, c * coefficient) for i, j, c in polynomial if c * coefficient)


def mul(left, right):
    terms = {}
    for i, j, c in left:
        for k, ell, d in right:
            terms[i + k, j + ell] = terms.get((i + k, j + ell), 0) + c * d
    return canonical(terms)


ONE = ((0, 0, 1),)


def product(items):
    out = ONE
    for item in items:
        out = mul(out, item)
    return out


def refinement(n, edges, root):
    graph = [[] for _ in range(n)]
    for u, v in edges:
        if not 0 <= u < n or not 0 <= v < n or u == v or v in graph[u]:
            raise ValueError("Invalid simple graph")
        graph[u].append(v)
        graph[v].append(u)
    seen = set()

    def visit(v, parent):
        if v in seen:
            raise ValueError("Expected a forest")
        seen.add(v)
        children = [visit(w, v) for w in graph[v] if w != parent]
        excluded_product = product(item[0] for item in children)
        deleted = product(add(item[0], item[1]) for item in children)
        numerator = add(deleted, scale(excluded_product, -1))
        if any(j < 1 for i, j, c in numerator):
            raise ArithmeticError("Nonpolynomial parent-count recurrence")
        excluded = add(excluded_product, scale(numerator, dy=-1))
        included = scale(excluded_product, dx=1, dy=1)
        return excluded, included, deleted

    if not 0 <= root < n:
        raise ValueError("Invalid root")
    excluded, included, deleted = visit(root, -1)
    total = add(excluded, included)
    for v in range(n):
        if v not in seen:
            a, b, d = visit(v, -1)
            total = mul(total, add(a, b))
            deleted = mul(deleted, add(a, b))
    return total, deleted


def attach_piece(n, edges, host_root, piece_n, piece_edges, piece_root):
    labels = {piece_root: host_root}
    for vertex in range(piece_n):
        if vertex != piece_root:
            labels[vertex] = n + len(labels) - 1
    result = list(edges) + [(labels[u], labels[v]) for u, v in piece_edges]
    return n + piece_n - 1, tuple(sorted(tuple(sorted(edge)) for edge in result))


def slice_polynomial(polynomial, endpoint):
    out = {}
    for i, j, coefficient in polynomial:
        if endpoint or j == 0:
            out[i] = out.get(i, 0) + coefficient
    degree = max(out, default=0)
    result = tuple(out.get(i, 0) for i in range(degree + 1))
    while len(result) > 1 and not result[-1]:
        result = result[:-1]
    return result


def homfly_terms(polynomial, n):
    terms = {}
    for i, j, coefficient in polynomial:
        for k in range(j + 1):
            powers = -n - 2 * k, n - 2 * i
            terms[powers] = terms.get(powers, 0) + coefficient * (-1) ** k * comb(j, k)
    return canonical(terms)


def rank_refinement(n, edges):
    if n > 14:
        raise ValueError("Subset-rank replay is bounded to 14 vertices")
    neighbors = [0] * n
    for u, v in edges:
        neighbors[u] |= 1 << v
        neighbors[v] |= 1 << u
    terms = {}
    for mask in range(1 << n):
        basis = {}
        for vertex in range(n):
            if not mask & (1 << vertex):
                continue
            row = neighbors[vertex] & mask
            while row:
                leading = row.bit_length() - 1
                if leading in basis:
                    row ^= basis[leading]
                else:
                    basis[leading] = row
                    break
        rank = len(basis)
        if rank % 2:
            raise ArithmeticError("Loopless adjacency rank must be even")
        half_rank, nullity = rank // 2, mask.bit_count() - rank
        for k in range(half_rank + 1):
            powers = half_rank + nullity, nullity + k
            terms[powers] = terms.get(powers, 0) + (-1) ** k * comb(half_rank, k)
    return canonical(terms)
