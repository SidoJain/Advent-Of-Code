import re

def parse_buttons(lines: list[str]) -> list[str]:
    text = "".join(lines)
    return re.findall(r"\[([^\]]+)\]", text)

def press(value: int, button: str) -> int:
    s = str(value)
    if button == "oct":
        return int(oct(value)[2:])
    if button == "bksp":
        return int(s[:-1]) if len(s) > 1 else 0
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        a, b = button.split("->")
        return int(s.replace(a, b))
    return int(button) if value == 0 else int(s + button)

def reachable_sum(buttons: list[str], presses: int = 3) -> int:
    seen = {0}
    frontier = {0}
    for _ in range(presses):
        frontier = {press(v, b) for v in frontier for b in buttons}
        seen |= frontier
    return sum(seen)

with open("../inputs/input5.txt", "r") as file:
    lines = file.readlines()

buttons = parse_buttons(lines)
print(reachable_sum(buttons))