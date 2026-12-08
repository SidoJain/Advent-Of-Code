def parse_barcode(lines: list[str]) -> str:
    return "".join(line.strip() for line in lines)

def min_instructions(barcode: str) -> int:
    n = len(barcode)
    for p in range(1, n + 1):
        slots = [None] * p
        ok = True
        for i, ch in enumerate(barcode):
            if ch == "?":
                continue
            r = i % p
            if slots[r] is None:
                slots[r] = ch
            elif slots[r] != ch:
                ok = False
                break
        if ok:
            return p
    return n

with open("../inputs/input4.txt", "r") as file:
    lines = file.readlines()

barcode = parse_barcode(lines)
print(min_instructions(barcode))