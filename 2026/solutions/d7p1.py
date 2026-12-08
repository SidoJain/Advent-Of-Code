import re

def parse_instructions(lines: list[str]) -> dict[str, tuple]:
    rules = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if m := re.fullmatch(r"([A-Z]+) is at (-?\d+),(-?\d+)", line):
            rules[m[1]] = ("at", int(m[2]), int(m[3]))
        elif m := re.fullmatch(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)", line):
            rules[m[1]] = ("from", int(m[2]), int(m[3]), m[4])
        elif m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            rules[m[1]] = ("between", m[2], m[3])
    return rules

def locate(name: str, rules: dict[str, tuple], cache: dict[str, tuple[int, int]]) -> tuple[int, int]:
    if name in cache:
        return cache[name]
    rule = rules[name]
    if rule[0] == "at":
        pos = (rule[1], rule[2])
    elif rule[0] == "from":
        bx, by = locate(rule[3], rules, cache)
        pos = (bx + rule[1], by + rule[2])
    else:
        ax, ay = locate(rule[1], rules, cache)
        bx, by = locate(rule[2], rules, cache)
        pos = ((ax + bx) // 2, (ay + by) // 2)
    cache[name] = pos
    return pos

with open("../inputs/input7.txt", "r") as file:
    lines = file.readlines()

rules = parse_instructions(lines)
x, y = locate("SHOVEL", rules, {})
print(f"{x},{y}")