from abc import ABC, abstractmethod


class GeometricObject(ABC):
    def __init__(self, color, filled):
        pass

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def volume(self):
        pass
