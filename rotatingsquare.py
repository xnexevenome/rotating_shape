import math
import grid
import shapes
import time
import msvcrt
import json
from vector import Vector

while True:
    dimension = int(input("Enter number of dimensions (2 or 3): "))
    size = int(input("Enter size: "))
    #interiorAngle = int(input("Enter interior angle or whatever its called: "))
    if dimension == 2:
        shapeEdges = int(input("Enter number of edges: "))
        gridSize = size * 2 + 2
        model = shapes.Shape2D(shapeEdges, size, Vector(gridSize/2, gridSize/2))
        break
    elif dimension == 3:
        shapeName = input("Enter name of shape (platonic solid): ").lower()
        with open("H:/GAMR1520/rotatingCube/shapesData.json", mode = "r", encoding = "utf-8") as file:
            gridSize = 100
            shapeData = json.load(file)
            models = [shapes.Model(shapeData[shapeName]["vertices"],shapeData[shapeName]["edgePairs"],size,Vector(20,20,0)),
                      shapes.Model(shapeData["cube"]["vertices"],shapeData["cube"]["edgePairs"],size,Vector(40,40,0))]
            models[0].rotateVertices(3,"y")
            #time.sleep(100)
        break
    else:
        continue
    
grid = grid.Grid(gridSize)

key = None
pastKey = None
rotation = {"x" : 0, "y" : 0, "z" : 0}
while True:
    if msvcrt.kbhit():
        key = msvcrt.getch().decode()
        if key == "+":
            increment = 0.05
        elif key == "-":
            increment = -0.05
        else:
            increment = 0
        try:
            rotation[pastKey] += increment
        except KeyError:
            pass
        pastKey = key
    for model in models:
        for axis in ["x", "y", "z"]:
            model.rotateVertices(rotation[axis], axis)
        grid.updateGrid(model)
    grid.displayGrid()
    grid.resetGrid()
    
