def parse_map(lines: list[str]) -> set[tuple[int, int]]:
    trees = set()
    for r, line in enumerate(lines):
        for c, ch in enumerate(line.strip()):
            if ch == "#":
                trees.add((r, c))
    return trees

def count_squares(trees: set[tuple[int, int]]) -> int:
    if not trees:
        return 0
    max_r = max(r for r, _ in trees)
    max_c = max(c for _, c in trees)
    limit = min(max_r, max_c)
    count = 0
    for r, c in trees:
        for k in range(1, limit + 1):
            if (r, c + k) in trees and (r + k, c) in trees and (r + k, c + k) in trees:
                count += 1
    return count

with open("../inputs/input3.txt", "r") as file:
    lines = file.readlines()

trees = parse_map(lines)
print(count_squares(trees))