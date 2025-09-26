from typing import List

from geo_objects.geometries.intersect import Intersect
from geo_objects.primitives.point import Point
from geo_objects.primitives.ray import Ray


class Geometries(Intersect):
    def __init__(self, intersects: List[Intersect]):
        self.intersects = intersects

    def find_intersections(self, ray: Ray) -> List[Point]:
        results: List[Point] = []
        for intersect in self.intersects:
            results += intersect.find_intersections(ray)
        return results