with open("2026/3/input.txt") as file:
    lines = [line.rstrip() for line in file]

lenghtWidth = len(lines)
lenghtHeight = len(lines[0])
print(lenghtWidth, lenghtHeight)
NumSquare = 0
for i in range(lenghtWidth-1):
    for j in range(lenghtHeight-1):
        if lines[i][j] == '#':
            for k in range(i, lenghtWidth):
                for l in range(j+1, lenghtHeight):
                    if lines[k][l] == '#':
                        diffX = k - i
                        diffY = l - j

                        if (((i + diffY < lenghtWidth) and (k + diffY < lenghtWidth) and (j - diffX < lenghtHeight) and (l - diffX < lenghtHeight))
                            and ((i + diffY >= 0) and (k + diffY >= 0) and (j - diffX >= 0) and (l - diffX >= 0))
                            and ((lines[i + diffY][j - diffX] == '#') and (lines[k + diffY][l - diffX] == '#'))):
                                
                                NumSquare += 1


print(NumSquare)