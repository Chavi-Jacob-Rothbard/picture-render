from abc import ABC, abstractmethod
from typing import List

from geo_objects.primitives.point import Point
from geo_objects.primitives.ray import Ray


class Intersect(ABC):
    @abstractmethod
    def find_intersections(self, ray: Ray) -> List[Point]:
        pass