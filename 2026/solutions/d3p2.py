def parse_map(lines: list[str]) -> set[tuple[int, int]]:
    trees = set()
    for r, line in enumerate(lines):
        for c, ch in enumerate(line.strip()):
            if ch == "#":
                trees.add((r, c))
    return trees

def count_squares(trees: set[tuple[int, int]]) -> int:
    count = 0
    for (r1, c1) in trees:
        for (r2, c2) in trees:
            dr, dc = r2 - r1, c2 - c1
            if dr > 0 and dc >= 0:
                wr, wc = -dc, dr
                if (r1 + wr, c1 + wc) in trees and (r2 + wr, c2 + wc) in trees:
                    count += 1
    return count

with open("../inputs/input3.txt", "r") as file:
    lines = file.readlines()

trees = parse_map(lines)
print(count_squares(trees))