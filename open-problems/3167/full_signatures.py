"""Exact full counting-signature operations for boundary sizes at most five.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""

from dataclasses import dataclass
from functools import lru_cache
from routing_signatures import Routing, join, routings


@lru_cache(maxsize=None)
def catalog(b):
    states = tuple(routings(b))
    return states, {state: i for i, state in enumerate(states)}


@lru_cache(maxsize=None)
def join_table(b):
    states, indices = catalog(b)
    return tuple(
        tuple(indices.get(join(first, second), -1) for second in states)
        for first in states
    )


@dataclass(frozen=True)
class Signature:
    degrees: tuple
    edges: tuple
    counts: tuple

    @property
    def boundary_size(self):
        return len(self.degrees)

    @property
    def deficit(self):
        return sum(4 - g for g in self.degrees)

    def live_ones(self):
        states, _ = catalog(self.boundary_size)
        return tuple(
            i
            for i, (state, count) in enumerate(zip(states, self.counts))
            if count == 1
            and all(
                h <= g and g - h <= 2
                for g, h in zip(self.degrees, state.degrees)
            )
        )

    def to_json(self):
        return {
            "degrees": self.degrees,
            "boundary_edges": self.edges,
            "counts": self.counts,
            "live_one_indices": self.live_ones(),
            "deficit": self.deficit,
        }


def leaf():
    states, _ = catalog(0)
    return Signature((), (), tuple(int(not s.closed) for s in states))


def introduce(signature):
    b = signature.boundary_size
    assert b < 5
    old, _ = catalog(b)
    new, indices = catalog(b + 1)
    counts = [0] * len(new)
    for state, count in zip(old, signature.counts):
        extended = Routing(state.degrees + (0,), state.pairs, state.closed)
        counts[indices[extended]] = count
    return Signature(signature.degrees + (0,), signature.edges, tuple(counts))


def add_edge(signature, u, v):
    assert 0 <= u < v < signature.boundary_size
    assert (u, v) not in signature.edges
    assert signature.degrees[u] < 4 and signature.degrees[v] < 4
    states, indices = catalog(signature.boundary_size)
    selected = tuple(int(i in (u, v)) for i in range(signature.boundary_size))
    edge_index = indices[Routing(selected, ((u, v),))]
    table = join_table(signature.boundary_size)
    counts = list(signature.counts)
    for i, count in enumerate(signature.counts):
        target = table[i][edge_index]
        if target >= 0:
            counts[target] = min(2, counts[target] + count)
    degrees = list(signature.degrees)
    degrees[u] += 1
    degrees[v] += 1
    return Signature(
        tuple(degrees), tuple(sorted(signature.edges + ((u, v),))), tuple(counts)
    )


def forget(signature, v):
    assert signature.degrees[v] == 4
    b = signature.boundary_size
    old, _ = catalog(b)
    new, indices = catalog(b - 1)
    counts = [0] * len(new)
    for state, count in zip(old, signature.counts):
        if state.degrees[v] != 2:
            continue
        degrees = state.degrees[:v] + state.degrees[v + 1 :]
        pairs = tuple(
            (u - (u > v), w - (w > v)) for u, w in state.pairs
        )
        target = indices[Routing(degrees, pairs, state.closed)]
        counts[target] = min(2, counts[target] + count)
    edges = tuple(
        (u - (u > v), w - (w > v))
        for u, w in signature.edges
        if v not in (u, w)
    )
    return Signature(
        signature.degrees[:v] + signature.degrees[v + 1 :], edges, tuple(counts)
    )


def relabel(signature, order):
    b = signature.boundary_size
    assert sorted(order) == list(range(b))
    inverse = {old: new for new, old in enumerate(order)}
    states, indices = catalog(b)
    counts = [0] * len(states)
    for state, count in zip(states, signature.counts):
        pairs = tuple(
            sorted(tuple(sorted((inverse[u], inverse[v]))) for u, v in state.pairs)
        )
        target = Routing(
            tuple(state.degrees[i] for i in order), pairs, state.closed
        )
        counts[indices[target]] = count
    edges = tuple(
        sorted(tuple(sorted((inverse[u], inverse[v]))) for u, v in signature.edges)
    )
    return Signature(tuple(signature.degrees[i] for i in order), edges, tuple(counts))


def glue(first, second):
    assert first.boundary_size == second.boundary_size
    assert not (set(first.edges) & set(second.edges))
    degrees = tuple(a + b for a, b in zip(first.degrees, second.degrees))
    assert all(g <= 4 for g in degrees)
    counts = [0] * len(first.counts)
    table = join_table(first.boundary_size)
    first_support = [(i, n) for i, n in enumerate(first.counts) if n]
    second_support = [(i, n) for i, n in enumerate(second.counts) if n]
    for i, a in first_support:
        for j, b in second_support:
            target = table[i][j]
            if target >= 0:
                counts[target] = min(2, counts[target] + a * b)
    return Signature(
        degrees, tuple(sorted(first.edges + second.edges)), tuple(counts)
    )


def project(signature):
    states, _ = catalog(signature.boundary_size)
    return Signature(
        signature.degrees,
        signature.edges,
        tuple(
            count
            if all(
                h <= g and g - h <= 2
                for g, h in zip(signature.degrees, state.degrees)
            )
            else 0
            for state, count in zip(states, signature.counts)
        ),
    )
