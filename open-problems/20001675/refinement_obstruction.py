"""Replay the exact rooted surgery, point-count, and HOMFLY certificates.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""



def adjacency(n, edges):
    out = [set() for _ in range(n)]
    for u, v in edges:
        if not 0 <= u < n or not 0 <= v < n or u == v or v in out[u]:
            raise ValueError("Invalid simple graph edge")
        out[u].add(v)
        out[v].add(u)
    return out
