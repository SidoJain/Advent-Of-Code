import re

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

def run(program: list[tuple[str, int, str | None, int]], acc: int) -> int:
    for op, x, cond, y in program:
        if cond == "<" and not acc < y:
            continue
        if cond == ">" and not acc > y:
            continue
        acc = acc + x if op == "add" else x - acc
    return acc

with open("../inputs/input11.txt", "r") as file:
    lines = file.readlines()

program = parse_program(lines)
print(run(program, 2026))