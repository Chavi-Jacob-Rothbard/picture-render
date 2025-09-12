import math
import pytest

from geo_objects.primitives.vector import Vector


class TestVector:
    @pytest.fixture
    def v1(self) -> Vector:
        return Vector(1, 2, 3)

    @pytest.fixture
    def v2(self) -> Vector:
        return Vector(-2, -4, -6)

    @pytest.fixture
    def zero_vector(self) -> Vector:
        return Vector(0, 0, 0)

    # --- dot_product ---
    def test_dot_product_regular(self, v1: Vector, v2: Vector) -> None:
        result = v1.dot_product(v2)
        # (1 * -2) + (2 * -4) + (3 * -6) = -28
        assert result == -28

    def test_dot_product_with_zero(self, v1: Vector, zero_vector: Vector) -> None:
        assert v1.dot_product(zero_vector) == 0

    # --- squared_length & length ---
    def test_squared_length(self, v1: Vector) -> None:
        assert v1.squared_length() == 1*1 + 2*2 + 3*3 == 14

    def test_length(self, v1: Vector) -> None:
        assert v1.length() == pytest.approx(math.sqrt(14))

    def test_length_of_zero_vector(self, zero_vector: Vector) -> None:
        assert zero_vector.length() == 0

    # --- scale ---
    def test_scale_up(self, v1: Vector) -> None:
        scaled = v1.scale(2)
        assert scaled.x == 2
        assert scaled.y == 4
        assert scaled.z == 6

    def test_scale_down(self, v1: Vector) -> None:
        scaled = v1.scale(0.5)
        assert scaled.x == 0.5
        assert scaled.y == 1
        assert scaled.z == 1.5

    def test_scale_by_zero(self, v1: Vector) -> None:
        scaled = v1.scale(0)
        assert scaled.x == 0
        assert scaled.y == 0
        assert scaled.z == 0

    # --- normalize ---
    def test_normalize_regular_vector(self, v1: Vector) -> None:
        normalized = v1.normalize()
        # נבדוק שהאורך קרוב ל־1
        assert normalized.length() == pytest.approx(1.0)

    def test_normalize_unit_vector(self) -> None:
        v = Vector(0, 0, 5)
        normalized = v.normalize()
        assert normalized.x == 0
        assert normalized.y == 0
        assert normalized.z == 1

    def test_normalize_zero_vector_raises(self, zero_vector: Vector) -> None:
        with pytest.raises(ZeroDivisionError):
            zero_vector.normalize()

    # --- cross_product ---
    def test_cross_product_perpendicular(self) -> None:
        v1 = Vector(1, 0, 0)
        v2 = Vector(0, 1, 0)
        cross = v1.cross_product(v2)
        # (1,0,0) × (0,1,0) = (0,0,1)
        assert cross.x == 0
        assert cross.y == 0
        assert cross.z == 1

    def test_cross_product_parallel(self, v1: Vector, v2: Vector) -> None:
        cross = v1.cross_product(v2)
        # וקטורים מקבילים -> מכפלה וקטורית היא אפס
        assert cross.x == 0
        assert cross.y == 0
        assert cross.z == 0
