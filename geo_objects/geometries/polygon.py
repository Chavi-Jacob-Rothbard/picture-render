from typing import List

from geo_objects.geometries.geometry import Geometry
from geo_objects.geometries.plane import Plane
from geo_objects.primitives.point import Point
from geo_objects.primitives.vector import Vector


class Polygon(Geometry):
    def __init__(self, vertices: List[Point], plane: Plane) -> None:
        self._vertices = vertices
        self._plane = plane

    def get_normal(self, point: Point) -> Vector:
        return self._plane.get_normal(point)