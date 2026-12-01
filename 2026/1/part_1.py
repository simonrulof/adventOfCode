with open("2026/1/input.txt") as file:
    lines = [line.rstrip() for line in file]


dictNumbers = {}
for number in lines:
    if (number in dictNumbers):
        dictNumbers[number] += 1
    else:
        dictNumbers[number] = 1

dictNumbers = sorted(dictNumbers.items(), key=lambda item: item[1])

code = 1
for (number, occurences) in dictNumbers[-3:]:
    code *= int(number)

print(code)