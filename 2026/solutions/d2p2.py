from collections import Counter

def parse_program(lines: list[str]) -> str:
    return "".join(line.strip() for line in lines)

def max_distance(program: str, start: int = 0) -> int:
    order = "roygbv"
    remaining = Counter(program)
    pos = start
    total = 0
    for _ in range(len(program)):
        best_dist = 0
        best_target = pos
        for color, count in remaining.items():
            if count == 0:
                continue
            target = order.index(color)
            dist = (target - pos) % 6
            if dist == 0:
                dist = 6
            if dist > best_dist:
                best_dist = dist
                best_target = target
        remaining[order[best_target]] -= 1
        total += best_dist
        pos = best_target
    return total

with open("../inputs/input2.txt", "r") as file:
    lines = file.readlines()

program = parse_program(lines)
print(max_distance(program))