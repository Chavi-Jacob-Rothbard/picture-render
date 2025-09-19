from geo_objects.geometries.radial_geometries.radial_geometry import RadialGeometry
from geo_objects.primitives.point import Point
from geo_objects.primitives.vector import Vector


class Sphere(RadialGeometry):
    def __init__(self, center: Point, radius: float) -> None:
        super().__init__(radius)
        self._center = center

    def get_normal(self, point: Point) -> Vector:
        v1 = point - self._center
        return v1.normalize()
