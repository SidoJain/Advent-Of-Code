def parse_program(lines: list[str]) -> str:
    return "".join(line.strip() for line in lines)

def total_distance(program: str, start: int = 0) -> int:
    order = "roygbv"
    pos = start
    total = 0
    for color in program:
        target = order.index(color)
        dist = (target - pos) % 6
        if dist == 0:
            dist = 6
        total += dist
        pos = target
    return total

with open("../inputs/input2.txt", "r") as file:
    lines = file.readlines()

program = parse_program(lines)
print(total_distance(program))