from utils import computeDist

with open("2026/2/input.txt") as file:
    lines = [line.rstrip() for line in file]

def bestPosOrderFromCurrPos(currPos, path):
    bestPath = currPos
    iCurrPos = path.index(currPos)
    if iCurrPos != 0:
        bestPath += path[:iCurrPos:-1] + path[iCurrPos-1::-1]
    else:
        bestPath += path[:iCurrPos:-1]

    return bestPath

path = "roygbv"
movements = lines[0]
currPos = "r"

bestPosFromCurrPos = bestPosOrderFromCurrPos(currPos, path)

bestPath = ""
for nextPos in bestPosFromCurrPos:
    bestPath += nextPos * movements.count(nextPos)

dist = computeDist(path, bestPath, currPos)

print(dist)