from abc import ABC, abstractmethod

from geo_objects.primitives.point import Point


class Geometry(ABC):
    @abstractmethod
    def get_normal(self, point: Point):
        pass
