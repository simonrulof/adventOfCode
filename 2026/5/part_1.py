from utils import FancyMicrowave
        
visitedNumbers = []

def fillCombinations(buttons, startCombination, numMissingPress):
    if numMissingPress == 0:
        return [startCombination] 
    
    allCombinations = [startCombination]
    for button in buttons:
        newStartCombination = startCombination.copy()
        newStartCombination.append(button)
        allCombinations += fillCombinations(buttons, newStartCombination, numMissingPress - 1)

    return allCombinations


with open("2026/5/input.txt") as file:
    lines = [line.rstrip() for line in file]

buttons = lines[0].split(' ')

combinations = []
numberOfPress = 3

combinations = fillCombinations(buttons, combinations, numberOfPress)

possibleValues = []
for combination in combinations:
    microwave = FancyMicrowave()
    for button in combination:
        microwave.press(button)

    if microwave.value not in possibleValues:
        possibleValues.append(microwave.value)

total = 0
for value in possibleValues:
    total += int(value)

print(total)