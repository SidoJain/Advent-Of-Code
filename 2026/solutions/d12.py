import heapq
from collections import deque

DOORS = "tblr"
STEP_OUT = {"t": (-1, 0), "b": (1, 0), "l": (0, -1), "r": (0, 1)}
OPPOSITE = {"t": "b", "b": "t", "l": "r", "r": "l"}
INF = float("inf")

def parse_rooms(text: str) -> dict[str, tuple[list[str], list[str]]]:
    rooms = {}
    for block in text.strip().split("\n\n\n"):
        header, recursive, mundane = block.strip().split("\n\n")
        name = header.split('"')[1]
        rooms[name] = (recursive.strip().split("\n"), mundane.strip().split("\n"))
    return rooms

def door_cells(n: int) -> dict[str, tuple[int, int]]:
    mid = n // 2
    return {"t": (0, mid), "b": (n - 1, mid), "l": (mid, 0), "r": (mid, n - 1)}

def mundane_costs(shape: list[str]) -> dict[tuple[str, str], float]:
    n = len(shape)
    cells = door_cells(n)
    costs = {}
    for a, start in cells.items():
        dist = {start: 0}
        queue = deque([start])
        while queue:
            r, c = queue.popleft()
            for dr, dc in STEP_OUT.values():
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and shape[nr][nc] == "." and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    queue.append((nr, nc))
        for b, end in cells.items():
            costs[(a, b)] = dist.get(end, INF)
    return costs

def extend_level(rooms: dict[str, tuple[list[str], list[str]]], costs: dict[str, dict[tuple[str, str], float]]) -> dict[str, dict[tuple[str, str], float]]:
    out = {}
    for name, (template, _) in rooms.items():
        n = len(template)
        cells = door_cells(n)
        table = {}
        for a, (r0, c0) in cells.items():
            dist = {(r0, c0, a): 0}
            heap = [(0, r0, c0, a)]
            while heap:
                d, r, c, door = heapq.heappop(heap)
                if d > dist[(r, c, door)]:
                    continue
                inner = costs[template[r][c]]
                for other in DOORS:
                    if other == door:
                        continue
                    nd = d + inner[(door, other)]
                    if nd < dist.get((r, c, other), INF):
                        dist[(r, c, other)] = nd
                        heapq.heappush(heap, (nd, r, c, other))
                dr, dc = STEP_OUT[door]
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n:
                    key = (nr, nc, OPPOSITE[door])
                    if d + 1 < dist.get(key, INF):
                        dist[key] = d + 1
                        heapq.heappush(heap, (d + 1, *key))
            for b, (r1, c1) in cells.items():
                table[(a, b)] = dist.get((r1, c1, b), INF)
        out[name] = table
    return out

def fewest_steps(rooms: dict[str, tuple[list[str], list[str]]], levels: int) -> int:
    costs = {name: mundane_costs(shape) for name, (_, shape) in rooms.items()}
    for _ in range(levels):
        costs = extend_level(rooms, costs)
    return int(costs["T"][("l", "r")])

with open("../inputs/input12.txt", "r") as file:
    text = file.read()

rooms = parse_rooms(text)
print(fewest_steps(rooms, levels=9))