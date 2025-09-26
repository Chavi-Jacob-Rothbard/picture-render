import math
from typing import List

from geo_objects.geometries.radial_geometries.radial_geometry import RadialGeometry
from geo_objects.primitives.point import Point
from geo_objects.primitives.ray import Ray
from geo_objects.primitives.vector import Vector


class Sphere(RadialGeometry):
    def __init__(self, center: Point, radius: float) -> None:
        super().__init__(radius)
        self._center = center

    def get_normal(self, point: Point) -> Vector:
        v1 = point - self._center
        return v1.normalize()

    def find_intersections(self, ray: Ray) -> List[Point]:
        result: List[Point] = []
        u = self._center - ray.p0
        tm = u.dot_product(ray.direction)
        d = math.sqrt(u.squared_length() - tm ** 2)
        if d <= self._radius:
            return []
        th = math.sqrt(self._radius ** 2 - d ** 2)
        if tm + th > 0:
            result.append(ray.p0 + ray.direction.scale(tm + th))
        if tm - th > 0:
            result.append(ray.p0 + ray.direction.scale(tm - th))
        return result
