from vector import Vector
import math

class Edge:
    def __init__(self, vertices: tuple[Vector, Vector]):
        self.vertices = vertices

class Face:
    def __init__(self, edges: list[Edge]):
        self.edges = edges

class Model:
    def __init__(self, vertices, edgePairs, radius, center: Vector):
        self.vertices = [Vector(i[0]*radius,i[1]*radius,i[2]*radius) + center for i in vertices]
        self.edgePairs = edgePairs
        self.center = center

    def rotateVertices(self, angle: float, axis: str | Vector = "z"):
        for i in range(len(self.vertices)):
            tVector = self.vertices[i] - self.center
            rVector = tVector.rotate(angle, axis)
            self.vertices[i] = rVector + self.center

                    