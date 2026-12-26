"""Exhaustive five-terminal join checks, not all-orders signature saturation.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""

import itertools
from dataclasses import dataclass


@dataclass(frozen=True)
class Routing:
    degrees: tuple
    pairs: tuple = ()
    closed: bool = False


def pairings(vertices):
    if not vertices:
        yield ()
        return
    first = vertices[0]
    for i, second in enumerate(vertices[1:], 1):
        rest = vertices[1:i] + vertices[i + 1 :]
        for suffix in pairings(rest):
            yield tuple(sorted(((first, second),) + suffix))


def routings(b):
    result = []
    for degrees in itertools.product(range(3), repeat=b):
        ends = tuple(v for v, d in enumerate(degrees) if d == 1)
        if ends:
            if len(ends) % 2 == 0:
                result.extend(Routing(degrees, pairs) for pairs in pairings(ends))
        elif not any(degrees):
            result.append(Routing(degrees))
        if all(d != 1 for d in degrees):
            result.append(Routing(degrees, closed=True))
    return result


def join(first, second):
    degrees = tuple(a + b for a, b in zip(first.degrees, second.degrees))
    if any(d > 2 for d in degrees):
        return None
    if first.closed or second.closed:
        if first.closed and second.closed:
            return None
        other = second if first.closed else first
        if any(other.degrees):
            return None
        return Routing(degrees, closed=True)

    adjacency = [[] for _ in degrees]
    for u, v in first.pairs + second.pairs:
        adjacency[u].append(v)
        adjacency[v].append(u)
    remaining = {v for v, neighbors in enumerate(adjacency) if neighbors}
    pairs = []
    cycles = 0
    while remaining:
        start = min(remaining)
        component = {start}
        pending = [start]
        while pending:
            for v in adjacency[pending.pop()]:
                if v not in component:
                    component.add(v)
                    pending.append(v)
        remaining -= component
        ends = sorted(v for v in component if len(adjacency[v]) == 1)
        if ends:
            assert len(ends) == 2
            pairs.append(tuple(ends))
        else:
            cycles += 1
    if cycles:
        if cycles != 1 or pairs:
            return None
        return Routing(degrees, closed=True)
    return Routing(degrees, tuple(sorted(pairs)))
