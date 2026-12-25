"""Exact rooted independence and matching data for finite trees.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""



def add(a, b):
    out = [0] * max(len(a), len(b))
    for i, value in enumerate(a):
        out[i] += value
    for i, value in enumerate(b):
        out[i] += value
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i + j] += u * v
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)


def product(items):
    result = (1,)
    for item in items:
        result = mul(result, item)
    return result


def shift(a):
    return (0,) + a


def rooted_data(n, edges, root):
    adjacency = [[] for _ in range(n)]
    for u, v in edges:
        adjacency[u].append(v)
        adjacency[v].append(u)
    if not 0 <= root < n or len(edges) != n - 1:
        raise ValueError("Expected a rooted nonempty tree")
    seen = set()

    def visit(v, parent):
        if v in seen:
            raise ValueError("Cycle in tree")
        seen.add(v)
        children = [visit(w, v) for w in adjacency[v] if w != parent]
        i_out = product(d[0] for d in children)
        i_in = shift(product(d[1] for d in children))
        m_out = product(d[2] for d in children)
        m_in = (0,)
        for j, child in enumerate(children):
            m_in = add(
                m_in,
                shift(product(d[3] if k == j else d[2] for k, d in enumerate(children))),
            )
        return add(i_out, i_in), i_out, add(m_out, m_in), m_out

    result = visit(root, -1)
    if len(seen) != n:
        raise ValueError("Disconnected tree")
    return result
