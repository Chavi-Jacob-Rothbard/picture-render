from geo_objects.geometries.radial_geometries.radial_geometry import RadialGeometry
from geo_objects.primitives.point import Point
from geo_objects.primitives.ray import Ray
from geo_objects.primitives.vector import Vector


class Tube(RadialGeometry):
    def __init__(self, axis: Ray, radius: float) -> None:
        super().__init__(radius)
        self._axis = axis

    def get_normal(self, point: Point) -> Vector:
        t = self._axis.direction.dot_product(point - self._axis.p0)
        o = self._axis.p0 + (self._axis.direction.scale(t))
        normal = point - o
        return normal.normalize()