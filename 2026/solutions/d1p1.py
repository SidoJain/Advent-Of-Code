from collections import Counter
from math import prod

def parse_ids(lines: list[str]) -> list[int]:
    ids = []
    for line in lines:
        line = line.strip()
        if line:
            ids.append(int(line))
    return ids

def top_three_product(ids: list[int]) -> int:
    counts = Counter(ids)
    top3 = [id for id, _ in counts.most_common(3)]
    return prod(top3)

with open("../inputs/input1.txt", "r") as file:
    lines = file.readlines()

ids = parse_ids(lines)
print(top_three_product(ids))