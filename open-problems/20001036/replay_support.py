"""Helpers shared by materialize.py and replay_entrypoint.py.

The originals live in the unpublished campaign tree. The checks are the same;
the reviewed graph data are read from the JSON files published beside this one.
"""

import json
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent


def publish(action, *, status, **_):
    """Report progress on stderr; the campaign's own status files are not published."""
    print(f"[{status}] {action}", file=sys.stderr, flush=True)


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n")


def palette_graph(matrix, k):
    n = len(matrix)
    if not n or type(k) is not int or not 1 <= k <= 16:
        raise ValueError("Need a nonempty matrix and 1 <= k <= 16")
    if any(len(row) != n for row in matrix) or any(
        type(c) is not int or not 0 <= c <= k for row in matrix for c in row
    ):
        raise ValueError("Capacities must be square integers in 0,...,k")
    if any(matrix[u][u] for u in range(n)):
        raise ValueError("Prototype loops are not permitted")
    return {
        "n": n,
        "k": k,
        "arcs": [
            {"tail": u, "head": v, "labels": list(range(1, c + 1))}
            for u, row in enumerate(matrix) for v, c in enumerate(row) if c
        ],
    }


def fixed_data():
    """Reviewed C and k, the Reviewer's endpoint masks, and the row coefficients A.

    C, k and the masks come from different files than copies-6000.json, so the
    caller's comparison against the copies file is a real cross-check.
    """
    construction = json.loads((HERE / "full-certificate.construction.json").read_text())
    reviewer = json.loads((HERE / "reviewer-exact-copy-replay.json").read_text())
    published = json.loads((HERE / "copies-6000.json").read_text())
    matrix, masks = construction["C"], reviewer["endpoint_masks"]
    if construction["k"] != 6 or len(matrix) != 16 or len(masks) != 16:
        raise ValueError("The assigned fixed graph must have sixteen types and six labels")
    rows = [
        [c - int(bool(masks[u] & (1 << v))) for v, c in enumerate(row)]
        for u, row in enumerate(matrix)
    ]
    if (
        rows != published["A"] or masks != published["R_masks"]
        or any(masks[u] & (1 << u) for u in range(16))
    ):
        raise ValueError("The saved exact endpoint and row data are inconsistent")
    return {"C": matrix, "k": construction["k"], "R_masks": masks}, rows


def replay(rows, copies):
    if len(copies) != 16 or min(copies) < 1:
        raise ValueError("Every original type needs a positive copy count")
    deficits = [sum(a * m for a, m in zip(row, copies)) for row in rows]
    if min(deficits) < 1:
        raise ValueError(f"A fixed actual source row is not strict: {deficits}")
    return deficits


def size(matrix, copies):
    return {
        "vertices": sum(copies),
        "arcs": sum(
            copies[u] * copies[v]
            for u, row in enumerate(matrix) for v, c in enumerate(row) if c
        ),
        "labelled_incidences": sum(
            copies[u] * copies[v] * c
            for u, row in enumerate(matrix) for v, c in enumerate(row)
        ),
    }
