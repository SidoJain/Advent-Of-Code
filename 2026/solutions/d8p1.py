import re

def parse_input(lines: list[str]) -> tuple[str, int, int]:
    text = "\n".join(lines)
    seed = re.search(r"[Ss]eed:?\s*([a-zA-Z]+)", text)[1]
    start = int(re.search(r"[Ss]tart:?\s*(\d+)", text)[1])
    length = int(re.search(r"[Ll]ength:?\s*(\d+)", text)[1])
    return seed, start, length

def password(seed: str, start: int, length: int) -> str:
    s = list(seed)
    needed = start - 1 + length
    n = 1
    while len(s) < needed:
        s.extend(reversed(s[n - 1 : n - 1 + n]))
        n += 1
    return "".join(s[start - 1 : start - 1 + length])

with open("../inputs/input8.txt", "r") as file:
    lines = file.readlines()

seed, start, length = parse_input(lines)
print(password(seed, start, length))