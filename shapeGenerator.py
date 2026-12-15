import json
import math
from vector import Vector

def createVertices(offsets: list[list[tuple[int,bool]]]) -> list[list[float]]:
    vertices = []
    for coordCombo in offsets:
        combos = [[]]
        for coord in coordCombo:
            newCombos = []
            for combo in combos:
                newCombos.append(combo + [coord[0]])
                if coord[1]:
                    newCombos.append(combo + [-coord[0]])
            combos = newCombos[:]
        vertices += combos
    return vertices

def createEdgePairs(vertices: list[list]) -> list[tuple[int,int]]:
    vectorVertices = [Vector(vertices[i][0],vertices[i][1],vertices[i][2]) for i in range(len(vertices))]
    count = 0
    edgePairs = []
    edgeDistances = {}
    for vector1 in vectorVertices:
        print(repr(vector1))
        count += 1
        for vector2 in vectorVertices[count:]:
            edgeDistances[(vectorVertices.index(vector1),vectorVertices.index(vector2))] = (vector1 - vector2).magnitude()
    smallestEdgeDistance = 0
    for key, value in edgeDistances.items():
        bread = key
        if value < smallestEdgeDistance or smallestEdgeDistance == 0:
            smallestEdgeDistance = value
    for key, value in edgeDistances.items():
        if abs(value - smallestEdgeDistance) < 0.00001:
            edgePairs.append(key)
    return edgePairs

phi = (1+math.sqrt(5)) / 2
tetrahedronVertices = createVertices([
    [(1,False),(1,False),(1,False)],
    [(1,False),(-1,False),(-1,False)],
    [(-1,False),(1,False),(-1,False)],
    [(-1,False),(-1,False),(1,False)]
    ])
tetrahedronEdgePairs = createEdgePairs(tetrahedronVertices)

octahedronVertices = createVertices([
    [(1,True),(0,False),(0,False)],
    [(0,False),(1,True),(0,False)],
    [(0,False),(0,False),(1,True)]
    ])
octahedronEdgePairs = createEdgePairs(octahedronVertices)

cubeVertices = createVertices([
    [(1,True),(1,True),(1,True)]
    ])
cubeEdgePairs = createEdgePairs(cubeVertices)

icosahedronVertices = createVertices([
    [(0,False),(1,True),(phi,True)],
    [(1,True),(phi,True),(0,False)],
    [(phi,True),(0,False),(1,True)]
    ])
icosahedronEdgePairs = createEdgePairs(icosahedronVertices)

dodecahedronVertices = createVertices([
    [(1,True),(1,True),(1,True)],
    [(0,False),(1/phi,True),(phi,True)],
    [(1/phi,True),(phi,True),(0,False)],
    [(phi,True),(0,False),(1/phi,True)]
    ])
dodecahedronEdgePairs = createEdgePairs(dodecahedronVertices)

shapeData = {
    "tetrahedron" : {"vertices" : tetrahedronVertices, "edgePairs" : tetrahedronEdgePairs},
    "octahedron" : {"vertices" : octahedronVertices, "edgePairs" : octahedronEdgePairs},
    "cube" : {"vertices" : cubeVertices, "edgePairs" : cubeEdgePairs},
    "icosahedron" : {"vertices" : icosahedronVertices, "edgePairs" : icosahedronEdgePairs},
    "dodecahedron" : {"vertices" : dodecahedronVertices, "edgePairs" : dodecahedronEdgePairs},
    }
print(createVertices([
    [(1,True),(1,True),(1,True)],
    [(0,False),(1/phi,True),(phi,True)],
    [(1/phi,True),(phi,True),(0,False)],
    [(phi,True),(0,False),(1/phi,True)]
    ]))
with open("H:/GAMR1520/rotatingCube/shapesData.json", mode = "w", encoding = "utf-8") as file:
    json.dump(shapeData, file, indent = 2)