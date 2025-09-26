from typing import Tuple

import pytest

from geo_objects.geometries.plane import Plane
from geo_objects.primitives.point import Point
from geo_objects.primitives.vector import Vector

class TestPlane:
    @pytest.fixture
    def correct_plane(self) -> Plane:
        point = Point(1, 0, 0)
        s = Vector(0, 1, 0)
        t = Vector(0, 0, 1)
        return Plane(point, s, t)

    @pytest.fixture
    def incorrect_plane(self) -> Tuple[Point, Vector, Vector]:
        point = Point(0, 1, 0)
        s = Vector(2, 0, 0)
        t = Vector(1, 0, 0)
        return point, s, t

    @staticmethod
    def test_incorrect_init(incorrect_plane: Tuple[Point, Vector, Vector]) -> None:
        with pytest.raises(ValueError):
            Plane(incorrect_plane[0], incorrect_plane[1], incorrect_plane[2])

    def test_get_normal(self, correct_plane: Plane) -> None:
        assert correct_plane.get_normal(Point(1, 7.54698, 9.4689)) == Vector(1, 0, 0)

    def test_incorrect_get_normal(self, correct_plane: Plane) -> None:
        with pytest.raises(ValueError):
            correct_plane.get_normal(Point(8, 2, 3))


import pytest
from geo_objects.primitives.point import Point
from geo_objects.primitives.vector import Vector
from geo_objects.primitives.ray import Ray
from geo_objects.geometries.plane import Plane


class TestPlaneFindIntersections:
    @pytest.fixture
    def plane(self) -> Plane:
        p1 = Point(0, 0, 0)
        p2 = Vector(1, 0, 0)
        p3 = Vector(0, 1, 0)
        return Plane(p1, p2, p3)

    def test_ray_intersects_plane(self, plane: Plane):
        ray = Ray(Point(0, 0, 1), Vector(0, 0, -1))
        result = plane.find_intersections(ray)
        assert result is not None
        assert len(result) == 1
        assert result[0] == Point(0, 0, 0)

    def test_ray_parallel_outside_plane(self, plane: Plane):
        ray = Ray(Point(0, 0, 1), Vector(1, 0, 0))
        result = plane.find_intersections(ray)
        assert result is None or len(result) == 0

    def test_ray_inside_plane(self, plane: Plane):
        ray = Ray(Point(0, 0, 0), Vector(1, 1, 0))
        result = plane.find_intersections(ray)
        assert result is None or len(result) == 0

    def test_ray_pointing_away_from_plane(self, plane: Plane):
        ray = Ray(Point(0, 0, 1), Vector(0, 0, 1))
        result = plane.find_intersections(ray)
        assert result is None or len(result) == 0

    def test_ray_starting_on_plane(self, plane: Plane):
        ray = Ray(Point(1, 1, 0), Vector(0, 0, 1))
        result = plane.find_intersections(ray)
        assert result is None or len(result) == 0
