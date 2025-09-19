from geo_objects.geometries.geometry import Geometry
from geo_objects.primitives.point import Point
from geo_objects.primitives.vector import Vector


class Plane(Geometry):
    def __init__(self, p1: Point, p2: Point, p3: Point) -> None:
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3

    def get_normal(self) -> Vector:
        v1 = Vector(self.p1) - self.p2