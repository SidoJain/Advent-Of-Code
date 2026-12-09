from typing import Optional

Cell = tuple[int, int]

DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPP = {"U": "D", "D": "U", "L": "R", "R": "L"}
SHAPE_OF = {
    frozenset("UD"): "|", frozenset("LR"): "-", frozenset("DR"): "F",
    frozenset("DL"): "7", frozenset("UR"): "L", frozenset("UL"): "J",
}
DIRS_OF = {v: k for k, v in SHAPE_OF.items()}
BASE = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

def parse_board(lines: list[str]) -> list[str]:
    return [line.strip() for line in lines if line.strip()]

class LoopSolver:
    def __init__(self, board: list[str]) -> None:
        self.cells = [(r, c) for r, row in enumerate(board) for c, ch in enumerate(row) if ch != "#"]
        index = {rc: i for i, rc in enumerate(self.cells)}
        self.n = len(self.cells)
        self.eu = []
        self.ev = []
        self.adj = [[] for _ in range(self.n)]
        self.edge_at = [{} for _ in range(self.n)]
        for i, (r, c) in enumerate(self.cells):
            for d in "RD":
                dr, dc = DIRS[d]
                j = index.get((r + dr, c + dc))
                if j is None:
                    continue
                e = len(self.eu)
                self.eu.append(i)
                self.ev.append(j)
                self.adj[i].append(e)
                self.adj[j].append(e)
                self.edge_at[i][d] = e
                self.edge_at[j][OPP[d]] = e

        self.state = [-1] * len(self.eu)
        self.on = [0] * self.n                    # wires on per cell
        self.und = [len(a) for a in self.adj]     # undecided wires per cell
        self.oe = list(range(self.n))             # other end of the chain
        self.ln = [0] * self.n                    # chain length in edges
        self.trail = []
        self.cq = []
        self.eq = []

        for i, (r, c) in enumerate(self.cells):
            ch = board[r][c]
            if ch not in DIRS_OF:
                continue
            for d in DIRS:
                e = self.edge_at[i].get(d)
                if d in DIRS_OF[ch]:
                    if e is None:
                        raise ValueError("fixed trace points at an obstruction or the edge")
                    self.eq.append((e, 1))
                elif e is not None:
                    self.eq.append((e, 0))
        self.cq.extend(range(self.n))

    def _set(self, arr: list[int], i: int, val: int) -> None:
        self.trail.append((arr, i, arr[i]))
        arr[i] = val

    def undo(self, mark: int) -> None:
        t = self.trail
        while len(t) > mark:
            arr, i, old = t.pop()
            arr[i] = old

    def set_edge(self, e: int, val: int) -> bool:
        cur = self.state[e]
        if cur != -1:
            return cur == val
        u, v = self.eu[e], self.ev[e]
        self._set(self.state, e, val)
        self._set(self.und, u, self.und[u] - 1)
        self._set(self.und, v, self.und[v] - 1)
        self.cq.append(u)
        self.cq.append(v)
        if val == 0:
            return True

        self._set(self.on, u, self.on[u] + 1)
        self._set(self.on, v, self.on[v] + 1)
        if self.on[u] > 2 or self.on[v] > 2:
            return False

        e1, e2 = self.oe[u], self.oe[v]
        if e1 == v:
            return self.ln[u] + 1 == self.n

        total = self.ln[e1] + self.ln[e2] + 1
        self._set(self.oe, e1, e2)
        self._set(self.oe, e2, e1)
        self._set(self.ln, e1, total)
        self._set(self.ln, e2, total)

        closable = total + 1 == self.n
        for f in self.adj[e1]:
            if self.state[f] == -1 and self.eu[f] + self.ev[f] - e1 == e2:
                self.eq.append((f, 1 if closable else 0))
        return True

    def propagate(self) -> bool:
        while self.eq or self.cq:
            while self.eq:
                e, val = self.eq.pop()
                if not self.set_edge(e, val):
                    return False
            if self.cq:
                c = self.cq.pop()
                on, und = self.on[c], self.und[c]
                if on > 2 or on + und < 2:
                    return False
                if und and (on == 2 or on + und == 2):
                    val = 0 if on == 2 else 1
                    for e in self.adj[c]:
                        if self.state[e] == -1:
                            self.eq.append((e, val))
        return True

    def choose(self) -> Optional[int]:
        best = None
        best_key = None
        for i in range(self.n):
            if self.und[i] == 0:
                continue
            key = (self.und[i], -self.on[i])
            if best_key is None or key < best_key:
                best_key, best = key, i
        if best is None:
            return None
        for e in self.adj[best]:
            if self.state[e] == -1:
                return e
        return None

    def dfs(self) -> bool:
        pick = self.choose()
        if pick is None:
            return True
        mark = len(self.trail)
        for val in (1, 0):
            self.cq.clear()
            self.eq.clear()
            self.eq.append((pick, val))
            if self.propagate() and self.dfs():
                return True
            self.undo(mark)
        return False

    def solve(self) -> bool:
        return self.propagate() and self.dfs()

    def shapes(self) -> dict[Cell, str]:
        out = {}
        for i, cell in enumerate(self.cells):
            ds = frozenset(d for d, e in self.edge_at[i].items() if self.state[e] == 1)
            out[cell] = SHAPE_OF[ds]
        return out

def repair(board: list[str]) -> dict[Cell, str]:
    solver = LoopSolver(board)
    if not solver.solve():
        raise ValueError("no single loop exists")
    return solver.shapes()

def print_time(shapes: dict[Cell, str]) -> int:
    return sum(BASE[s] * (1 + r + 1000 * c) for (r, c), s in shapes.items())

with open("../inputs/input9.txt", "r") as file:
    lines = file.readlines()

board = parse_board(lines)
shapes = repair(board)
print(print_time(shapes))