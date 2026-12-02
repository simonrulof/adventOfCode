def computeDist(path, movements, currPos):
    distTraveled = 0

    for nextPos in movements:
        if nextPos == currPos:
            distTraveled += len(path)
        else:
            iNextPos = path.index(nextPos)
            iCurrPos = path.index(currPos)
            distTraveled += (iNextPos - iCurrPos) % len(path)

        currPos = nextPos
    return distTraveled