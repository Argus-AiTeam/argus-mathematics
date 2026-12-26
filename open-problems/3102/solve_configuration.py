"""Find positive move certificates; a solver miss never certifies unsolvability.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""

from collections import deque
import time
from pebbling import ADJ, DIST, replay


ARCS = tuple((v, w) for v in range(64) for w in ADJ[v])


class NoPositiveCertificate(RuntimeError):
    def __init__(self, report):
        self.report = report
        super().__init__(f"No positive certificate obtained: {report['solver_message']}")


def remove_cycles(flow):
    while True:
        color = [0] * 64
        parent = {}
        cycle = None

        def visit(v):
            nonlocal cycle
            color[v] = 1
            for i, (tail, w) in enumerate(ARCS):
                if tail != v or flow[i] == 0:
                    continue
                if color[w] == 0:
                    parent[w] = (v, i)
                    if visit(w):
                        return True
                elif color[w] == 1:
                    cycle = [i]
                    u = v
                    while u != w:
                        u, edge = parent[u]
                        cycle.append(edge)
                    return True
            color[v] = 2
            return False

        for v in range(64):
            if color[v] == 0 and visit(v):
                break
        if cycle is None:
            return
        amount = min(flow[i] for i in cycle)
        for i in cycle:
            flow[i] -= amount


def schedule(flow):
    incoming = [0] * 64
    outgoing = [[] for _ in range(64)]
    for (v, w), n in zip(ARCS, flow):
        if n:
            incoming[w] += 1
            outgoing[v].append((w, n))
    queue = deque(v for v in range(64) if incoming[v] == 0)
    moves = []
    visited = 0
    while queue:
        v = queue.popleft()
        visited += 1
        for w, n in outgoing[v]:
            moves.append((v, w, n))
            incoming[w] -= 1
            if incoming[w] == 0:
                queue.append(w)
    if visited != 64:
        raise ValueError("The cycle-removal result is not acyclic")
    return moves


def find_solution(c, root, seconds=30, *, greedy=False, optimize_moves=True):
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp

    if len(c) != 64 or any(type(n) is not int or n < 0 for n in c):
        raise ValueError("A configuration needs 64 nonnegative integers")
    if type(root) is not int or not 0 <= root < 64:
        raise ValueError("The root must be a vertex index in [0,63]")
    if c[root]:
        return [], {"solver_status": 0, "solver_message": "Root already occupied"}
    a = np.zeros((65, len(ARCS)))
    upper = np.full(len(ARCS), 63.0)
    for i, (v, w) in enumerate(ARCS):
        a[v, i] = 2
        a[w, i] = -1
        if v == root:
            upper[i] = 0
        if greedy and DIST[w][root] >= DIST[v][root]:
            upper[i] = 0
        if w == root:
            a[64, i] = -1
    rhs = np.r_[c, -1]
    start = time.perf_counter()
    result = milp(
        np.ones(len(ARCS)) if optimize_moves else np.zeros(len(ARCS)),
        integrality=np.ones(len(ARCS)),
        bounds=Bounds(np.zeros(len(ARCS)), upper),
        constraints=LinearConstraint(a, np.full(65, -np.inf), rhs),
        options={"time_limit": seconds, "mip_rel_gap": 0, "threads": 1},
    )
    report = {
        "solver_status": int(result.status),
        "solver_message": result.message,
        "elapsed_seconds": time.perf_counter() - start,
        "greedy_arcs_only": greedy,
        "objective": "minimum_moves" if optimize_moves else "feasibility",
        "status_is_not_an_unsolvability_certificate": True,
    }
    if result.x is None:
        raise NoPositiveCertificate(report)
    flow = np.rint(result.x).astype(int).tolist()
    if max(abs(x - n) for x, n in zip(result.x, flow)) > 1e-6:
        raise ValueError("The numerical flow is not integral")
    if any(n < 0 or n > bound for n, bound in zip(flow, upper)):
        raise ValueError("The flow violates an arc bound")
    if any(sum(int(a[i, j]) * n for j, n in enumerate(flow)) > rhs[i]
           for i in range(65)):
        raise ValueError("The rounded flow violates an exact balance constraint")
    remove_cycles(flow)
    moves = schedule(flow)
    replay(c, root, moves)
    return moves, report
