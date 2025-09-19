from abc import abstractmethod

from geo_objects.geometries.geometry import Geometry
from geo_objects.primitives.point import Point
from geo_objects.primitives.vector import Vector


class RadialGeometry(Geometry):
    def __init__(self, radius: float) -> None:
        self._radius = radius

    @abstractmethod
    def get_normal(self, point: Point) -> Vector:
        pass

