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