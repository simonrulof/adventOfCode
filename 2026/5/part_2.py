import sys

from utils import FancyMicrowave

sys.setrecursionlimit(10000)

visitedNumbers = []

def fillVisitedNumbers(buttons, currValue):
    if currValue not in visitedNumbers:
        visitedNumbers.append(currValue)
    else:
        return

    for button in buttons:
        microwave = FancyMicrowave(currValue)
        microwave.press(button)

        if len(microwave.value) > 4:
            continue

        fillVisitedNumbers(buttons, microwave.value)

    

with open("2026/5/input.txt") as file:
    lines = [line.rstrip() for line in file]

buttons = lines[0].split(' ')

numberOfPress = 3

fillVisitedNumbers(buttons, "0")

total = 0
for visitedNumber in visitedNumbers:
    total += int(visitedNumber)

print(total)