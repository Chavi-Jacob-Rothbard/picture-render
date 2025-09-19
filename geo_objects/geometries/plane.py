from geo_objects.geometries.geometry import Geometry
from geo_objects.primitives.point import Point
from geo_objects.primitives.vector import Vector


class Plane(Geometry):
    def __init__(self, p1: Point, p2: Point, p3: Point) -> None:
        self._p1 = p1
        self._p2 = p2
        self._p3 = p3

    def _get_normal(self) -> Vector:
        v1 = self._p1 - self._p2
        v2 = self._p1 - self._p3
        product = v1.cross_product(v2)
        return product.normalize()

    def get_normal(self, _: Point) -> Vector:
        return self._get_normal()
