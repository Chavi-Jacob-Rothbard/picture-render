import pytest

from geo_objects.primitives.point import Point
from geo_objects.primitives.vector import Vector


class TestPoint:
    @pytest.fixture
    def p1(self) -> Point:
        return Point(1.0, 2.0, 3.0)

    @pytest.fixture
    def p2(self) -> Point:
        return Point(4.0, 5.0, 6.0)

    def test_eq_true(self) -> None:
        p1 = Point(1.0, 2.0, 3.0)
        p2 = Point(1.0, 2.0, 3.0)
        assert p1 == p2

    def test_eq_false(self) -> None:
        p1 = Point(1.0, 2.0, 3.0)
        p2 = Point(1.0, 2.0, 3.1)
        assert p1 != p2

    def test_str(self, p1: Point) -> None:
        assert str(p1) == "1.0, 2.0, 3.0"

    def test_add_vector(self, p1: Point) -> None:
        v = Vector(1.0, -1.0, 2.0)
        result = p1 + v
        assert isinstance(result, Point)
        assert result.x == 2.0
        assert result.y == 1.0
        assert result.z == 5.0

    def test_subtract_point(self, p1: Point, p2: Point) -> None:
        v = p2 - p1
        assert isinstance(v, Vector)
        assert v.x == 3.0
        assert v.y == 3.0
        assert v.z == 3.0

    def test_subtract_same_point_results_zero_vector(self, p1: Point) -> None:
        with pytest.raises(ValueError):
            p1 - p1


    def test_to_vector(self, p1: Point) -> None:
        vector = p1.to_vector()
        assert type(vector) == Vector
        assert vector.x == p1.x
        assert vector.y == p1.y
        assert vector.z == p1.z