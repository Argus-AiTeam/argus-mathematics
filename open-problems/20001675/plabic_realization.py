"""Explicit colored disk maps realizing tree quivers, with a non-reduced tail.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""

from collections import Counter
from refinement_obstruction import adjacency


def realize(n, edges):
    graph = adjacency(n, edges)
    if n < 2 or len(edges) != n - 1:
        raise ValueError("Expected a tree with at least two vertices")
    depth = {0: 0}
    stack = [0]
    while stack:
        v = stack.pop()
        for w in graph[v]:
            if w not in depth:
                depth[w] = depth[v] + 1
                stack.append(w)
    if len(depth) != n:
        raise ValueError("Disconnected input")
    neighbors = [sorted(row) for row in graph]
    polygons = [[(v, i) for i in range(2 * (len(graph[v]) + 2))] for v in range(n)]
    parent = {u: u for polygon in polygons for u in polygon}

    def find(u):
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    for v, w in edges:
        i, j = 2 * neighbors[v].index(w), 2 * neighbors[w].index(v)
        parent[find((v, i))] = find((w, j + 1))
        parent[find((v, i + 1))] = find((w, j))
    classes = {}
    for u in parent:
        classes.setdefault(find(u), []).append(u)
    groups = sorted(sorted(group) for group in classes.values())
    labels = {u: f"v{j}" for j, group in enumerate(groups) for u in group}
    colors = {}
    for j, group in enumerate(groups):
        color_set = {(depth[v] + i) % 2 for v, i in group}
        assert len(color_set) == 1
        colors[f"v{j}"] = color_set.pop()
    faces = {f"cell{v}": [labels[u] for u in polygon] for v, polygon in enumerate(polygons)}
    uses = Counter(tuple(sorted((u, face[(i + 1) % len(face)]))) for face in faces.values() for i, u in enumerate(face))
    exposed = {}
    for face in faces.values():
        for i, u in enumerate(face):
            v = face[(i + 1) % len(face)]
            if uses[tuple(sorted((u, v)))] == 1:
                assert u not in exposed
                exposed[u] = v
    start = min(exposed)
    perimeter, u = [], start
    while u not in perimeter:
        perimeter.append(u)
        u = exposed[u]
    assert u == start and len(perimeter) == len(exposed) == 6*n - 2
    boundary = [f"b{j}" for j in range(len(perimeter))]
    for b in boundary:
        colors[b] = 0
    graph_edges = set(uses)
    graph_edges.update(tuple(sorted((u, b))) for u, b in zip(perimeter, boundary))
    tail_neighbor = perimeter[0]
    colors["tail"] = 1 - colors[tail_neighbor]
    graph_edges.add(tuple(sorted((tail_neighbor, "tail"))))
    for j in range(len(perimeter)):
        next_j = (j + 1) % len(perimeter)
        face = [perimeter[next_j], perimeter[j], boundary[j], boundary[next_j]]
        if j == 0:
            face = [perimeter[next_j], perimeter[j], "tail", perimeter[j], boundary[j], boundary[next_j]]
        faces[f"boundary{j}"] = face
    boundary_arcs = [tuple(sorted((boundary[j], boundary[(j + 1) % len(boundary)]))) for j in range(len(boundary))]
    sphere_faces = {**faces, "outside": [boundary[0]] + list(reversed(boundary[1:]))}
    dart_faces, next_dart = {}, {}
    for name, face in sphere_faces.items():
        for i, u in enumerate(face):
            v, w = face[(i + 1) % len(face)], face[(i + 2) % len(face)]
            assert (u, v) not in dart_faces
            dart_faces[(u, v)] = name
            next_dart[(u, v)] = (v, w)
    augmented = graph_edges | set(boundary_arcs)
    assert set(dart_faces) == {(u, v) for edge in augmented for u, v in (edge, tuple(reversed(edge)))}
    graph_neighbors = {vertex: set() for vertex in colors}
    for u, v in graph_edges:
        graph_neighbors[u].add(v)
        graph_neighbors[v].add(u)
    reached, stack = set(), [tail_neighbor]
    while stack:
        vertex = stack.pop()
        if vertex not in reached:
            reached.add(vertex)
            stack.extend(graph_neighbors[vertex] - reached)
    assert reached == set(colors)
    rotation = {}
    for vertex in colors:
        darts = {dart for dart in dart_faces if dart[0] == vertex}
        first = min(darts)
        current, cycle = first, []
        while current not in cycle:
            cycle.append(current)
            current = next_dart[(current[1], current[0])]
        assert current == first and set(cycle) == darts
        rotation[vertex] = [dart[1] for dart in cycle]
    assert len(colors) - len(augmented) + len(sphere_faces) == 2
    degree = Counter(v for edge in graph_edges for v in edge)
    assert all(degree[b] == 1 and colors[b] == 0 for b in boundary)
    assert degree["tail"] == 1 and degree[tail_neighbor] >= 3
    quiver = []
    for u, v in graph_edges:
        if colors[u] == colors[v]:
            continue
        black, white = (u, v) if colors[u] == 0 else (v, u)
        source, target = dart_faces[(white, black)], dart_faces[(black, white)]
        if source.startswith("cell") and target.startswith("cell"):
            quiver.append((int(source[4:]), int(target[4:])))
    assert sorted(tuple(sorted(edge)) for edge in quiver) == sorted(tuple(sorted(edge)) for edge in edges)
    return {
        "tree_vertices": n,
        "tree_edges": edges,
        "color_convention": "0=black, 1=white; all face cycles are clockwise",
        "vertices": [{"id": v, "color": colors[v]} for v in sorted(colors)],
        "edges": sorted(graph_edges),
        "boundary_clockwise": boundary,
        "disk_faces": faces,
        "boundary_arcs_not_graph_edges": boundary_arcs,
        "sphere_rotation": rotation,
        "quiver_arrows": sorted(quiver),
        "non_reduced_certificate": {"opposite_color_interior_leaf": "tail",
                                    "neighbor": tail_neighbor,
                                    "neighbor_degree": degree[tail_neighbor],
                                    "containing_boundary_face": "boundary0"},
        "embedding_certificate": {"sphere_euler_characteristic": 2,
                                  "single_rotation_at_every_vertex": True,
                                  "connected": True},
    }
