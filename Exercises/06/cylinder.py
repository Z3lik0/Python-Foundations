from geometric_object import GeometricObject
from math import pi


class Cylinder(GeometricObject):
    def __init__(self, color, filled, radius, height):
        self.color = color
        self.filled = filled
        self.radius = radius
        self.height = height

    def area(self):
        A = 2 * pi * self.radius**2  + 2 * pi * self.radius * self.height
        return A

    def volume(self):
        V = pi* self.radius**2 * self.height
        return V
