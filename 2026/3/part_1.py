with open("2026/3/input.txt") as file:
    lines = [line.rstrip() for line in file]

NumSquare = 0
for i in range(len(lines)-1):
    for j in range(len(lines[i])-1):
        if lines[i][j] == '#':
            for k in range(i+1, len(lines)):
                if lines[k][j] == '#' and lines[k][j+k-i] == '#' and lines[i][j+k-i] == '#':
                    NumSquare += 1

print(NumSquare)