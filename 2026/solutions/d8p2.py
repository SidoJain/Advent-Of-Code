import re
from math import isqrt

def parse_input(lines: list[str]) -> tuple[str, int, int]:
    text = "\n".join(lines)
    seed = re.search(r"[Ss]eed:?\s*([a-zA-Z]+)", text)[1]
    start = int(re.search(r"[Ss]tart:?\s*(\d+)", text)[1])
    length = int(re.search(r"[Ll]ength:?\s*(\d+)", text)[1])
    return seed, start, length

def char_at(seed: str, p: int) -> str:
    n0 = len(seed)
    while p >= n0:
        m = p - n0
        t = (isqrt(8 * m + 1) - 1) // 2   # largest t with t(t+1)/2 <= m
        n = t + 1                          # step that appended position p
        k = p - (n0 + (n - 1) * n // 2)    # offset inside that step's copied block
        p = 2 * n - 2 - k                  # where that letter was copied from
    return seed[p]

def password(seed: str, start: int, length: int) -> str:
    return "".join(char_at(seed, start - 1 + i) for i in range(length))

with open("../inputs/input8.txt", "r") as file:
    lines = file.readlines()

seed, start, length = parse_input(lines)
print(password(seed, start + 100000000000000, length))