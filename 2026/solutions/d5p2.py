import re
from collections import deque

LIMIT = 9999

def parse_buttons(lines: list[str]) -> list[str]:
    text = "".join(lines)
    return re.findall(r"\[([^\]]+)\]", text)

def press(value: int, button: str) -> int:
    s = str(value)
    if button == "oct":
        new = int(oct(value)[2:])
    elif button == "bksp":
        new = int(s[:-1]) if len(s) > 1 else 0
    elif button.startswith("*"):
        new = value * int(button[1:])
    elif button.startswith("/"):
        new = value // int(button[1:])
    elif "->" in button:
        a, b = button.split("->")
        new = int(s.replace(a, b))
    else:
        new = int(button) if value == 0 else int(s + button)
    return new if new <= LIMIT else value

def reachable_sum(buttons: list[str]) -> int:
    seen = {0}
    queue = deque([0])
    while queue:
        v = queue.popleft()
        for b in buttons:
            nv = press(v, b)
            if nv not in seen:
                seen.add(nv)
                queue.append(nv)
    return sum(seen)

with open("../inputs/input5.txt", "r") as file:
    lines = file.readlines()

buttons = parse_buttons(lines)
print(reachable_sum(buttons))