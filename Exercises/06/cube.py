from geometric_object import GeometricObject


class Cube(GeometricObject):
    def __init__(self, color, filled, side_length):
        self.color = color
        self.filled = filled
        self.side_length = side_length

    def area(self):
        return 6 *self.side**2

    def volume(self):
        return self.side**3
