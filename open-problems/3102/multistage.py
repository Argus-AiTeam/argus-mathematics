"""Exact prefix-resource certificates for multistage pebbling.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""

from pebbling import ADJ, replay


def resource_demand(moves, root):
    if type(root) is not int or not 0 <= root < 64:
        raise ValueError("The root must be a vertex index in [0,63]")
    balance = [0] * 64
    demand = [0] * 64
    for v, w, n in moves:
        if (type(v) is not int or type(w) is not int
                or not 0 <= v < 64 or not 0 <= w < 64
                or w not in ADJ[v] or type(n) is not int or n < 0):
            raise ValueError(f"Invalid move batch {(v, w, n)}")
        balance[v] -= 2 * n
        balance[w] += n
        demand[v] = max(demand[v], -balance[v])
    demand[root] = max(demand[root], 1 - balance[root])
    replay(demand, root, moves)
    return demand


def trim_to_root(moves, root):
    original = resource_demand(moves, root)
    needed = [0] * 64
    needed[root] = 1
    retained = []
    for v, w, n in reversed(moves):
        used = min(n, needed[w])
        if used:
            retained.append((v, w, used))
            needed[w] -= used
            needed[v] += 2 * used
    retained.reverse()
    demand = resource_demand(retained, root)
    if any(n > c for n, c in zip(demand, original)):
        raise ValueError("Backward pruning increased an initial resource demand")
    return retained
