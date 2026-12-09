DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPP = {"U": "D", "D": "U", "L": "R", "R": "L"}
SHAPES = {
    "|": {"U", "D"},
    "-": {"L", "R"},
    "F": {"D", "R"},
    "7": {"D", "L"},
    "L": {"U", "R"},
    "J": {"U", "L"},
}
BASE = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

def parse_board(lines: list[str]) -> list[str]:
    return [line.strip() for line in lines if line.strip()]

def deduce(board: list[str]) -> dict[tuple[int, int], set[str]]:
    cand = {}
    for r, row in enumerate(board):
        for c, ch in enumerate(row):
            if ch == ".":
                cand[(r, c)] = set(SHAPES)
            elif ch in SHAPES:
                cand[(r, c)] = {ch}

    changed = True
    while changed:
        changed = False
        for (r, c), options in cand.items():
            if len(options) == 1 and board[r][c] != ".":
                continue
            for shape in list(options):
                ok = True
                for d, (dr, dc) in DIRS.items():
                    nb = cand.get((r + dr, c + dc))
                    connects = d in SHAPES[shape]
                    if connects:
                        if nb is None or not any(OPP[d] in SHAPES[s] for s in nb):
                            ok = False
                            break
                    elif nb is not None and all(OPP[d] in SHAPES[s] for s in nb):
                        ok = False
                        break
                if not ok:
                    options.discard(shape)
                    changed = True
    return cand

def print_time(cand: dict[tuple[int, int], set[str]]) -> int:
    total = 0
    for (r, c), options in cand.items():
        if len(options) == 1:
            shape = next(iter(options))
            total += BASE[shape] * (1 + r + 1000 * c)
    return total

with open("../inputs/input9.txt", "r") as file:
    lines = file.readlines()

board = parse_board(lines)
cand = deduce(board)
print(print_time(cand))