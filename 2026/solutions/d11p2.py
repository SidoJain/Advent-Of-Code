import re

INF = 10 ** 30

def parse_program(lines: list[str]) -> list[tuple[str, int, str | None, int]]:
    pattern = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")
    program = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        m = pattern.fullmatch(line)
        if m[1] is not None:
            op, x = "add", int(m[1])
        else:
            op, x = "sub", int(m[2])
        cond = m[3]
        y = int(m[4]) if m[4] is not None else 0
        program.append((op, x, cond, y))
    return program

def merge(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    intervals.sort()
    merged = []
    for lo, hi in intervals:
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    return merged

def count_inputs(program: list[tuple[str, int, str | None, int]], target: int) -> int:
    intervals = [(target, target)]
    for op, x, cond, y in reversed(program):
        if cond == "<":
            c_lo, c_hi = -INF, y - 1
        elif cond == ">":
            c_lo, c_hi = y + 1, INF
        else:
            c_lo, c_hi = -INF, INF
        new = []
        for lo, hi in intervals:
            a, b = (lo - x, hi - x) if op == "add" else (x - hi, x - lo)
            a, b = max(a, c_lo), min(b, c_hi)
            if a <= b:
                new.append((a, b))
            if cond is not None:
                if lo < c_lo:
                    new.append((lo, min(hi, c_lo - 1)))
                if hi > c_hi:
                    new.append((max(lo, c_hi + 1), hi))
        intervals = merge(new)
    return sum(hi - lo + 1 for lo, hi in intervals)

with open("../inputs/input11.txt", "r") as file:
    lines = file.readlines()

program = parse_program(lines)
print(count_inputs(program, 2026))