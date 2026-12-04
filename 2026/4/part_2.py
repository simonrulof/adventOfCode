from utils import getNumMinInstruct

with open("2026/4/input.txt") as file:
    lines = [line.rstrip() for line in file]

barCode = "".join(lines)

print(getNumMinInstruct(barCode))