import math

class Vector:
    def __init__(self, x: float, y: float, z: float = 0):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, other):
        return Vector(self.x * other.x, self.y * other.y, self.z * other.z)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y and self.z == other.z

    def __repr__(self):
        return f"{self.x},{self.y},{self.z}"

    def total(self):
        return self.x + self.y + self.z

    def magnitude(self):
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)

    def normalise(self):
        try:
            mult = 1 / self.magnitude()
            return self * Vector(mult, mult, mult)
        except ZeroDivisionError:
            return self

    def new(self):
        return Vector(self.x+1-1,self.y+1-1,self.z+1-1)

    def rotate(self, angle: float, axis: str | Vector = "z"):
        cos = math.cos(angle)
        sin = math.sin(angle)
        if type(axis) == Vector:
            xMult = Vector(axis.x**2*(1-cos)+cos, axis.x*axis.y*(1-cos)-axis.z*sin, axis.x*axis.z*(1-cos)+axis.y*sin)
            yMult = Vector(axis.x*axis.y*(1-cos)+axis.z*sin, axis.y**2*(1-cos)+cos, axis.y*axis.z*(1-cos)-axis.x*sin)
            zMult = Vector(axis.x*axis.z*(1-cos)-axis.y*sin, axis.y*axis.z*(1-cos)+axis.x*sin, axis.z**2*(1-cos)+cos)
        elif axis == "z":
            xMult = Vector(cos, -sin, 0)
            yMult = Vector(sin, cos, 0)
            zMult = Vector(0, 0, 1)
        elif axis == "y":
            xMult = Vector(cos, 0, sin)
            yMult = Vector(0, 1, 0)
            zMult = Vector(-sin, 0, cos)
        elif axis == "x":
            xMult = Vector(1, 0, 0)
            yMult = Vector(0, cos, -sin)
            zMult = Vector(0, sin, cos)
        else:
            return ValueError
        return Vector((self * xMult).total(), (self * yMult).total(), (self * zMult).total())