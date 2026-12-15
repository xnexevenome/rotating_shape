import os
import math
from vector import Vector
from shapes import Model
class Grid:
    def __init__(self, size: int):
        self.grid = []
        self.size = size
        self.characters = {
            "blank" : " ",
            "vertex" : "■",
            "horizontal" : "⎯",
            "vertical" : "│",
            "60+" : "╱",
            "60-" : "╲"
            }
        for i in range(size):
            self.grid.append([])
            for j in range(size):
                self.grid[i].append(self.characters["blank"])

    def displayGrid(self):
        os.system("cls")
        display = ""
        for i in range(self.size):
            row = ""
            for j in range(self.size):
                row += self.grid[j][i] + " "
            display += row + "\n"
        print(display)

    def resetGrid(self):
        for i in range(self.size):
            for j in range(self.size):
                self.grid[i][j] = self.characters["blank"]

    def drawLines(self, vectors: list, adjVectors: list[tuple]):
        for i in range(len(adjVectors)):
            s = vectors[adjVectors[i][0]] - vectors[adjVectors[i][1]]
            if s.x != 0:
                m = s.y / s.x
            else:
                m = 9999
            if m > math.tan(math.radians(80)) or m < math.tan(math.radians(100)):
                character = self.characters["vertical"]
            elif m > math.tan(math.radians(30)):
                character = self.characters["60-"]
            elif m < math.tan(math.radians(150)):
                character = self.characters["60+"]
            else:
                character = self.characters["horizontal"]
            if abs(s.x) >= abs(s.y):
                if s.x < 0:
                    increment = -1
                else:
                    increment = 1
                for x in range(increment,round(s.x),increment):
                    linePoint = vectors[adjVectors[i][1]] + Vector(x, x*m)
                    displayPoint = (round(linePoint.x), round(linePoint.y))
                    self.grid[displayPoint[0]][displayPoint[1]] = character
            else:
                if s.y < 0:
                    increment = -1
                else:
                    increment = 1
                for y in range(increment,round(s.y),increment):
                    linePoint = vectors[adjVectors[i][1]] + Vector(y/m, y)
                    displayPoint = (round(linePoint.x), round(linePoint.y))
                    self.grid[displayPoint[0]][displayPoint[1]] = character

    def drawVertices(self, vectors: list):
        for vector in vectors:
            displayVector = (round(vector.x), round(vector.y))
            self.grid[displayVector[0]][displayVector[1]] = self.characters["vertex"]


    def updateGrid(self, model: Model):
        vectors = model.vertices
        adjVectors = model.edgePairs
        self.drawLines(vectors,adjVectors)
        self.drawVertices(vectors)
        
        
        