from math import sqrt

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
            neighbor.neighbors.remove(self)
            neighbor.numberOfNeighbor -= 1

        self.neighbors = []
        self.numberOfNeighbor = 0

    def print(self, rec = True):
        print(f"{self.id} - {self.position} - {self.numberOfNeighbor}")
        if rec:
            print("***")
            for node in self.neighbors:
                node.print(False)
            print("***")


class Grid:

    nodes = []
    orderedNodes = []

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

    def getMiddleNode(self):
        startNode = self.getStartNode()
        prevNode = self.getNextNode(startNode, None)

        prevNode.position = (1, 0)

        self.orderedNodes = [startNode, prevNode]

        currNode = self.getNextNode(prevNode, startNode)
        startNode.removeAllNeighbors()

        while currNode and currNode.numberOfNeighbor > 0 and currNode not in self.orderedNodes:
            self.orderedNodes.append(currNode)

            if len(self.orderedNodes) >= 4:
                self.orderedNodes[-4].removeAllNeighbors()
            if currNode.numberOfNeighbor > 0:
                currNode = self.getNextNode(currNode, self.orderedNodes[-2])

        return self.orderedNodes[-1]