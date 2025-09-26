from abc import abstractmethod
from typing import List

from geo_objects.geometries.intersect import Intersect
from geo_objects.primitives.point import Point
from geo_objects.primitives.ray import Ray
from geo_objects.primitives.vector import Vector


class Geometry(Intersect):
    @abstractmethod
    def get_normal(self, point: Point) -> Vector:
        pass
