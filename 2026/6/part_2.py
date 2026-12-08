from utils import Node, Grid

with open("2026/6/input.txt") as file:
    lines = [line.rstrip() for line in file]

grid = Grid()

for line in lines:
    lineSplit = line.split("-")

    id = int(lineSplit[0])
    neighborIds = [int(x) for x in lineSplit[1].split(",")]

    if not grid.contains(id):
        grid.createNode(id)

    for neighborId in neighborIds:
        if not grid.contains(neighborId):
            grid.createNode(neighborId)

        grid.addNeighbor(id, neighborId)

grid.getMiddleNode()

for node in grid.orderedNodes:
    node.print(False)