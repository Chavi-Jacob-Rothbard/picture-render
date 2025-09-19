from abc import ABC, abstractmethod

from geo_objects.primitives.point import Point
from geo_objects.primitives.vector import Vector


class Geometry(ABC):
    @abstractmethod
    def get_normal(self, point: Point) -> Vector:
        pass
