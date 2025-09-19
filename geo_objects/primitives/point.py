from utils.util import Util
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geo_objects.primitives.vector import Vector

class Point:
    def __init__(self, x: float, y: float, z: float) -> None:
        self.x = x
        self.y = y
        self.z = z

    def __eq__(self, other: "Point") -> bool:
        return (Util.is_zero(self.x - other.x) and
                Util.is_zero(self.y - other.y) and
                Util.is_zero(self.z - other.z))

    def __str__(self) -> str:
        return f'{self.x}, {self.y}, {self.z}'


    def __add__(self, other: "Vector") -> "Point":
        return Point(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other: "Point") -> "Vector":
        from geo_objects.primitives.vector import Vector
        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)

    def to_vector(self) -> "Vector":
        from geo_objects.primitives.vector import Vector
        return Vector(self.x, self.y, self.z)
