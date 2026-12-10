import heapq
from collections import deque
from math import prod

def parse_regions(lines: list[str]) -> list[list[str]]:
    regions = []
    current = []
    for line in lines:
        line = line.rstrip("\n")
        if line.strip():
            current.append(line)
        elif current:
            regions.append(current)
            current = []
    if current:
        regions.append(current)
    return regions

def build(grid: list[str]) -> tuple[list[list[int]], list[int], tuple[int, ...]]:
    ids = {}
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch != "#":
                ids[(r, c)] = len(ids)
    moves = []
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        table = [0] * len(ids)
        for (r, c), i in ids.items():
            table[i] = ids.get((r + dr, c + dc), i)
        moves.append(table)

    near = [-1] * len(ids)
    queue = deque()
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "S":
                near[ids[(r, c)]] = 0
                queue.append(ids[(r, c)])
    while queue:
        u = queue.popleft()
        for table in moves:
            v = table[u]
            if near[v] == -1:
                near[v] = near[u] + 1
                queue.append(v)
    start = tuple(sorted(ids[(r, c)] for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"))
    return moves, near, start

def step(table: list[int], robots: tuple[int, ...]) -> tuple[int, ...]:
    occupied = set(robots)
    movers = {p for p in robots if table[p] != p}
    changed = True
    while changed:
        changed = False
        for p in list(movers):
            t = table[p]
            if t in occupied and t not in movers:
                movers.discard(p)
                changed = True
    return tuple(sorted(table[p] if p in movers else p for p in robots))

def min_instructions(grid: list[str]) -> int:
    moves, near, start = build(grid)
    best = {start: 0}
    heap = [(max(near[p] for p in start), 0, start)]
    while heap:
        f, neg_g, state = heapq.heappop(heap)
        g = -neg_g
        if g > best[state]:
            continue
        if f == g:
            return g
        for table in moves:
            nxt = step(table, state)
            ng = g + 1
            if ng < best.get(nxt, 10**9):
                best[nxt] = ng
                heapq.heappush(heap, (ng + max(near[p] for p in nxt), -ng, nxt))

with open("../inputs/input10.txt", "r") as file:
    lines = file.readlines()

regions = parse_regions(lines)
print(prod(min_instructions(region) for region in regions))