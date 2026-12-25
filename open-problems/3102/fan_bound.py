"""Generate candidate duals numerically, then check their bounds over rationals.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""

from pebbling import DIST, product_automorphisms, root_representatives


def cases():
    automorphisms = product_automorphisms()
    result = []
    for root in root_representatives():
        stabilizer = [a for a in automorphisms if a[root] == root]
        for heavy in range(64):
            if DIST[heavy][root] >= 4 and heavy == min(a[heavy] for a in stabilizer):
                result.append((root, heavy))
    return result
