from collections import deque

TARGETS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

def parse_manual(lines: list[str]) -> dict[str, set[str]]:
    graph: dict[str, set[str]] = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        light, rest = line.split("-", 1)
        for other in rest.split(","):
            other = other.strip()
            graph.setdefault(light, set()).add(other)
            graph.setdefault(other, set()).add(light)
    return graph

def bfs(graph: dict[str, set[str]], start: str) -> dict[str, int]:
    dist = {start: 0}
    queue = deque([start])
    while queue:
        v = queue.popleft()
        for nb in graph[v]:
            if nb not in dist:
                dist[nb] = dist[v] + 1
                queue.append(nb)
    return dist

def layout(graph: dict[str, set[str]]) -> dict[str, tuple[int, int]]:
    n = int(round(len(graph) ** 0.5))
    corners = [v for v in graph if len(graph[v]) == 2]
    c0 = corners[0]
    d0 = bfs(graph, c0)
    a = next(c for c in corners if d0[c] == n - 1)
    da = bfs(graph, a)
    coords = {}
    for v in graph:
        y = (d0[v] + da[v] - (n - 1)) // 2
        x = d0[v] - y
        coords[v] = (x, y)
    return coords

def orient(coords: dict[str, tuple[int, int]], targets: dict[str, tuple[int, int]]):
    for swap in (False, True):
        for sx in (1, -1):
            for sy in (1, -1):
                def t(p):
                    x, y = p
                    return (sx * y, sy * x) if swap else (sx * x, sy * y)

                tx, ty = t(coords["1"])
                dx = targets["1"][0] - tx
                dy = targets["1"][1] - ty
                def full(p):
                    q = t(p)
                    return (q[0] + dx, q[1] + dy)
                if all(full(coords[k]) == targets[k] for k in ("2", "3")):
                    return full
    raise ValueError("no orientation matches")

with open("../inputs/input6.txt", "r") as file:
    lines = file.readlines()

graph = parse_manual(lines)
coords = layout(graph)
place = orient(coords, TARGETS)
x, y = place(coords["2026"])
print(f"{x},{y}")