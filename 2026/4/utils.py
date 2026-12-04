def getNumMinInstruct(barCode):
    maxSize = len(barCode)

    for i in range(1, maxSize+1):
        numParts = maxSize // i + (maxSize % i != 0)
        parts = [barCode[j*i: min((j+1)*i, maxSize)] for j in range(numParts)]

        works = True
        for j in range(i):
            lockedLetter = "?"
            for k in range(numParts):
                if j > len(parts[k])-1:
                    continue
                if parts[k][j] != "?" and parts[k][j] != lockedLetter and lockedLetter != "?":
                    works = False
                    break
                if lockedLetter == '?' and parts[k][j] != '?':
                    lockedLetter = parts[k][j]

            if not works:
                break

        if works:
            return i

    return maxSize