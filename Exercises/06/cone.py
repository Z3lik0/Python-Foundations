from geometric_object import GeometricObject
from math import pi


class Cone(GeometricObject):
    def __init__(self, color, filled, radius, vertical_height, slant_height):
        self.color = color
        self.filled = filled
        self.radius = radius
        self.vertical_height = vertical_height
        self.slant_height = slant_height

    def area(self):
        A = pi * self.radius**2 + pi * self.radius * self.slant_height
        return A 

    def volume(self):
        V = 1/3 * pi * self.radius**2 * self.vertical_height
        return V
