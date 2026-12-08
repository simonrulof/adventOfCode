class Node:

    def __init__(self, id):
        self.neighbors = []
        self.id = id
        self.position = (0, 0)
        self.numberOfNeighbor = 0

    def addNeighbor(self, neighbor):
        self.neighbors.append(neighbor)
        self.numberOfNeighbor += 1

    def removeNeighbor(self, neighbor):
        self.neighbors.remove(neighbor)
        self.numberOfNeighbor -= 1

        neighbor.neighbors.remove(self)
        neighbor.numberOfNeighbor -= 1

    def removeAllNeighbors(self):
        for neighbor in self.neighbors:
            self.removeNeighbor(neighbor)

        print(len(self.neighbors), self.numberOfNeighbor)

    def print(self, rec = True):
        print(f"{self.id} - {self.position} - {self.numberOfNeighbor}")
        if rec:
            print("***")
            for node in self.neighbors:
                node.print(False)
            print("***")


class Grid:

    nodes = []

    def createNode(self, id):
        self.nodes.append(Node(id))

    def contains(self, id):
        for node in self.nodes:
            if node.id == id:
                return True

        return False

    def addNeighbor(self, id, neighborId):
        baseNode = None
        neighbor = None
        for node in self.nodes:
            if node.id == id:
                baseNode = node
            elif node.id == neighborId:
                neighbor = node

            if baseNode != None and neighbor != None:
                break
            
        baseNode.addNeighbor(neighbor)
        neighbor.addNeighbor(baseNode)

    def print(self):
        for node in self.nodes:
            node.print()

    def getStartNode(self):
        for node in self.nodes:
            if node.numberOfNeighbor == 2:
                return node

    def getNextNode(self, currNode, prevNode):
        return sorted(currNode.neighbors, key=lambda x: x.numberOfNeighbor if x != prevNode else 5)[0]

    def calculatePositions(self):
        startNode = self.getStartNode()
        prevNode = self.getNextNode(startNode, None)

        prevNode.position = (1, 0)
        increaseX = True
        increaseXValue = 1
        increaseYValue = -1

        visitedNodes = [startNode, prevNode]

        currNode = self.getNextNode(prevNode, startNode)
        startNode.removeAllNeighbors()
        startNode.print()

        while currNode and currNode.numberOfNeighbor > 0:
            visitedNodes.append(currNode)

            if visitedNodes[-2].numberOfNeighbor == 2:
                increaseX = not increaseX
                if increaseX:
                    increaseXValue *= -1
                else:
                    increaseYValue *= -1

            if increaseX:
                currNode.position = (visitedNodes[-2].position[0] + increaseXValue, visitedNodes[-2].position[1])
            else:
                currNode.position = (visitedNodes[-2].position[0], visitedNodes[-2].position[1] + increaseYValue)

            visitedNodes[-2].removeAllNeighbors()
            if currNode.numberOfNeighbor > 0:
                currNode = self.getNextNode(currNode, visitedNodes[-2])

        for node in visitedNodes:
            node.print(False)