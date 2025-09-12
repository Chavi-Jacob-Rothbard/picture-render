from geo_objects.primitives.vector import Vector
from utils.util import Util


class Point:
    def __init__(self, x: float, y: float, z: float) -> None:
        self.x = x
        self.y = y
        self.z = z

    def __eq__(self, other: "Point") -> bool:
        return (Util.is_zero(self.x - other.x) and
                Util.is_zero(self.y - self.y)
                and Util.is_zero(self.z - self.z))

    def __str__(self) -> str:
        return f'{self.x}, {self.y}, {self.z}'


    def add(self, other: Vector) -> "Point":
        return Point(self.x + other.x, self.y + other.y, self.z + other.z)

    def subtract(self, other: "Point") -> Vector:
        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)
