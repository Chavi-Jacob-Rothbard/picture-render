import pytest

from geo_objects.geometries.radial_geometries.sphere import Sphere
from geo_objects.primitives.point import Point
from geo_objects.primitives.ray import Ray
from geo_objects.primitives.vector import Vector


class TestSphereGetNormal:
    @pytest.fixture
    def sphere(self) -> Sphere:
        return Sphere(Point(0, 0, 0), 1.0)  # unit sphere at origin

    def test_normal_on_axis_x(self, sphere: Sphere):
        normal = sphere.get_normal(Point(1, 0, 0))
        assert normal == Vector(1, 0, 0)

    def test_normal_on_axis_y(self, sphere: Sphere):
        normal = sphere.get_normal(Point(0, -1, 0))
        assert normal == Vector(0, -1, 0)

    def test_normal_on_axis_z(self, sphere: Sphere):
        normal = sphere.get_normal(Point(0, 0, 1))
        assert normal == Vector(0, 0, 1)

    def test_normal_is_normalized(self, sphere: Sphere):
        point = Point(1, 1, 0)  # lies on circle of radius sqrt(2) but sphere radius is 1
        # to be on sphere, normalize point coordinates
        p = Point(1 / (2**0.5), 1 / (2**0.5), 0)
        normal = sphere.get_normal(p)
        assert abs(normal.length() - 1.0) < 1e-9

    def test_invalid_point_not_on_surface(self, sphere: Sphere):
        with pytest.raises(ValueError):
            sphere.get_normal(Point(0.5, 0.5, 0.5))  # inside sphere, not on surface


class TestSphereFindIntersections:
    @pytest.fixture
    def sphere(self) -> Sphere:
        return Sphere(Point(0, 0, 0), 1.0)  # unit sphere at origin

    def test_two_intersections(self, sphere: Sphere):
        ray = Ray(Point(-2, 0, 0), Vector(1, 0, 0))  # passes through sphere
        result = sphere.find_intersections(ray)
        assert result is not None
        assert len(result) == 2
        assert Point(-1, 0, 0) in result
        assert Point(1, 0, 0) in result

    def test_tangent(self, sphere: Sphere):
        ray = Ray(Point(0, 1, -1), Vector(0, 0, 1))  # tangent at (0,1,0)
        result = sphere.find_intersections(ray)
        assert result is not None
        assert len(result) == 1
        assert result[0] == Point(0, 1, 0)

    def test_no_intersection(self, sphere: Sphere):
        ray = Ray(Point(0, 2, 0), Vector(1, 0, 0))  # parallel above sphere
        result = sphere.find_intersections(ray)
        assert result is None or len(result) == 0

    def test_ray_starts_inside(self, sphere: Sphere):
        ray = Ray(Point(0, 0, 0), Vector(1, 0, 0))  # inside sphere
        result = sphere.find_intersections(ray)
        assert result is not None
        assert len(result) == 1
        assert result[0] == Point(1, 0, 0)

    def test_ray_starts_on_surface_outward(self, sphere: Sphere):
        ray = Ray(Point(1, 0, 0), Vector(1, 0, 0))  # starts on surface, goes out
        result = sphere.find_intersections(ray)
        assert result is None or len(result) == 0

    def test_ray_starts_on_surface_inward(self, sphere: Sphere):
        ray = Ray(Point(1, 0, 0), Vector(-1, 0, 0))  # starts on surface, goes inward
        result = sphere.find_intersections(ray)
        assert result is not None
        assert len(result) == 1
        assert result[0] == Point(-1, 0, 0)