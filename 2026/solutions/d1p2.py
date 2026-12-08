from collections import Counter
from math import prod

def parse_ids(lines: list[str]) -> list[int]:
    ids = []
    for line in lines:
        line = line.strip()
        if line:
            ids.append(int(line))
    return ids

def bottom_three_product(ids: list[int]) -> int:
    counts = Counter(ids)
    bottom3 = [id_ for id_, _ in sorted(counts.items(), key=lambda item: item[1])[:3]]
    return prod(bottom3)

with open("../inputs/input1.txt", "r") as file:
    lines = file.readlines()

ids = parse_ids(lines)
print(bottom_three_product(ids))