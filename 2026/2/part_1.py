from utils import computeDist

with open("2026/2/input.txt") as file:
    lines = [line.rstrip() for line in file]

path = "roygbv"
movements = lines[0]
currPos = "r"

print(computeDist(path, movements, currPos))