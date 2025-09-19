from geo_objects.geometries.radial_geometries.tube import Tube
from geo_objects.primitives.point import Point
from geo_objects.primitives.ray import Ray
from geo_objects.primitives.vector import Vector


class Cylinder(Tube):
    def __init__(self, height: float, axis: Ray, radius: float) -> None:
        super().__init__(axis, radius)
        self._height = height

    def get_normal(self, point: Point) -> Vector:
        pass