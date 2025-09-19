from typing import Dict

from geo_objects.geometries.geometry import Geometry
from geo_objects.primitives.point import Point
from geo_objects.primitives.vector import Vector


class Plane(Geometry):
    def __init__(self, p: Point, s: Vector, t: Vector) -> None:
        if self._is_normalized_vectors_similar(s, t):
            raise ValueError("The 3 points mustn't be on one line.")
        self._p = p
        self._s = s
        self._t = t

    @staticmethod
    def _get_d(point: Point, cartesian_dict: Dict[str, float]) -> float:
        return (-point.x * cartesian_dict['a'] +
                -point.y * cartesian_dict['b'] +
                -point.z * cartesian_dict['c'])


    def get_cartesian(self, point: Point) -> Dict[str, float]:
        cartesian_dict: Dict[str, float] = {}
        vector = self._get_normal()
        cartesian_dict['a'] = vector.x
        cartesian_dict['b'] = vector.y
        cartesian_dict['c'] = vector.z
        cartesian_dict['d'] = (self._get_d(point, cartesian_dict))
        return cartesian_dict


    @staticmethod
    def _is_normalized_vectors_similar(s: Vector, t: Vector) -> bool:
        v1 = s.normalize()
        v2 = t.normalize()
        return v1 == v2 or v1 == v2.scale(-1)

    def is_point_on_plane(self, point: Point) -> bool:
        return self.get_cartesian(point) == self.get_cartesian(self._p)


    def _get_normal(self) -> Vector:
        product = self._s.cross_product(self._t)
        return product.normalize()

    def get_normal(self, point: Point) -> Vector:
        if not self.is_point_on_plane(point):
            raise ValueError("Can't calculate the normal for a point that's not on the plane.")
        return self._get_normal()
