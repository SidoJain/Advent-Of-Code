def parse_barcodes(lines: list[str]) -> list[str]:
    return [line.strip() for line in lines if line.strip()]

def min_instructions(barcode: str) -> int:
    n = len(barcode)
    for p in range(1, n + 1):
        ok = True
        for r in range(p):
            known = {ch for ch in barcode[r::p] if ch != "?"}
            if len(known) > 1:
                ok = False
                break
        if ok:
            return p
    return n

def total_instructions(barcodes: list[str]) -> int:
    return sum(min_instructions(b) for b in barcodes)

with open("../inputs/input4.txt", "r") as file:
    lines = file.readlines()

barcodes = parse_barcodes(lines)
print(total_instructions(barcodes))