from typing import Tuple, List

import pytest

from geo_objects.geometries.plane import Plane
from geo_objects.geometries.polygon import Polygon
from geo_objects.primitives.point import Point
from geo_objects.primitives.vector import Vector


class TestPolygon:
    @pytest.fixture
    def correct_polygon(self) -> Polygon:
        p1 = Point(1, 0, 1)
        p2 = Point(1, 0, -1)
        p3 = Point(1, 1, 0)
        p4 = Point(1, -1, 0)
        plane = Plane(p1, Vector(0, 1, 0), Vector(0, 0, 1))
        return Polygon([p1, p2, p3, p4], plane)

    @pytest.fixture
    def incorrect_plane(self) -> Tuple[List[Point], Plane]:
        p1 = Point(1, 0, 1)
        p2 = Point(1, 0, -1)
        p3 = Point(1, 1, 0)
        p4 = Point(1, -1, 0)
        plane = Plane(Point(2, 2, 2), p2.to_vector(), p3.to_vector())
        return [p1, p2, p3, p4], plane

    @pytest.fixture
    def redundant_point(self) -> Tuple[List[Point], Plane]:
        p1 = Point(1, 0, 1)
        p2 = Point(1, 0, -1)
        p3 = Point(1, 1, 0)
        p4 = Point(1, 0, 0)
        plane = Plane(p1, p2.to_vector(), p3.to_vector())
        return [p1, p2, p3, p4], plane

    def test_incorrect_plane(self, incorrect_plane: Tuple[List[Point], Plane]) -> None:
        with pytest.raises(ValueError):
            Polygon(incorrect_plane[0], incorrect_plane[1])


    def test_redundant_point(self, redundant_point: Tuple[List[Point], Plane]) -> None:
        with pytest.raises(ValueError):
            Polygon(redundant_point[0], redundant_point[1])


    def test_get_normal(self, correct_polygon: Polygon) -> None:
        assert correct_polygon.get_normal(correct_polygon._vertices[0]) == Vector(1, 0, 0)
        

    def test_get_normal_out_of_polygon(self, correct_polygon: Polygon) -> None:
        with pytest.raises(ValueError):
            correct_polygon.get_normal(Point(2, 3, 4))