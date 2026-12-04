from utils import getNumMinInstruct

with open("2026/4/input.txt") as file:
    lines = [line.rstrip() for line in file]

numInstructions = 0
for barCode in lines:
    numInstructions += getNumMinInstruct(barCode)

print(numInstructions)