from collections import deque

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

def eccentricity(graph: dict[str, set[str]], start: str) -> int:
    dist = {start: 0}
    queue = deque([start])
    while queue:
        v = queue.popleft()
        for nb in graph[v]:
            if nb not in dist:
                dist[nb] = dist[v] + 1
                queue.append(nb)
    return max(dist.values())

def middle_light(graph: dict[str, set[str]]) -> str:
    return min(graph, key=lambda light: eccentricity(graph, light))

with open("../inputs/input6.txt", "r") as file:
    lines = file.readlines()

graph = parse_manual(lines)
print(middle_light(graph))