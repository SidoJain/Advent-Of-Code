import re
import numpy as np

def parse_instructions(lines: list[str]) -> list[tuple]:
    rules = []
    for line in lines:
        line = line.strip()
        if m := re.fullmatch(r"([A-Z]+) is at (-?\d+),(-?\d+)", line):
            rules.append(("at", m[1], int(m[2]), int(m[3])))
        elif m := re.fullmatch(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)", line):
            rules.append(("from", m[1], int(m[2]), int(m[3]), m[4]))
        elif m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            rules.append(("between", m[1], m[2], m[3]))
    return rules

def locate(rules: list[tuple], target: str) -> tuple[int, int]:
    names = sorted({n for r in rules for n in ([r[1]] if r[0] == "at" else [r[1], r[4]] if r[0] == "from" else r[1:4])})
    idx = {n: i for i, n in enumerate(names)}
    A = np.zeros((len(rules), len(names)))
    b = np.zeros((len(rules), 2))
    for row, r in enumerate(rules):
        if r[0] == "at":
            A[row, idx[r[1]]] = 1
            b[row] = (r[2], r[3])
        elif r[0] == "from":
            _, y, dx, dy, x = r
            A[row, idx[y]] += 1
            A[row, idx[x]] -= 1
            b[row] = (dx, dy)
        else:
            _, z, a, c = r
            A[row, idx[z]] += 2
            A[row, idx[a]] -= 1
            A[row, idx[c]] -= 1

    sol, *_ = np.linalg.lstsq(A, b, rcond=None)
    x, y = sol[idx[target]]
    return round(x), round(y)

with open("../inputs/input7.txt", "r") as file:
    lines = file.readlines()

rules = parse_instructions(lines)
x, y = locate(rules, target="X")
print(f"{x},{y}")