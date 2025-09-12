import pytest
from geo_objects.primitives.point import Point
from geo_objects.primitives.vector import Vector
from geo_objects.primitives.ray import Ray


@pytest.fixture
def ray_origin():
    return Point(0, 0, 0)


@pytest.fixture
def ray_direction():
    return Vector(1, 0, 0)


@pytest.fixture
def ray(ray_origin, ray_direction):
    return Ray(ray_origin, ray_direction)


def test_ray_init_and_str(ray, ray_origin, ray_direction):
    assert ray.p0 == ray_origin
    assert ray.direction == ray_direction

    s = str(ray)
    assert "p0:" in s
    assert "direction:" in s
    assert "0, 0, 0" in s
    assert "1, 0, 0" in s


def test_ray_equality_same(ray_origin, ray_direction):
    ray1 = Ray(ray_origin, ray_direction)
    ray2 = Ray(Point(0, 0, 0), Vector(1, 0, 0))

    assert ray1 == ray2


def test_ray_equality_different_point(ray_direction):
    ray1 = Ray(Point(0, 0, 0), ray_direction)
    ray2 = Ray(Point(1, 0, 0), ray_direction)

    assert ray1 != ray2


def test_ray_equality_different_direction(ray_origin):
    ray1 = Ray(ray_origin, Vector(1, 0, 0))
    ray2 = Ray(ray_origin, Vector(0, 1, 0))

    assert ray1 != ray2
