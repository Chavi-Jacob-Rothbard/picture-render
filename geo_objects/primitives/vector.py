import math

from geo_objects.primitives.point import Point


class Vector(Point):
    def __init__(self, x: float, y: float, z: float):
        if x == y == z == 0:
            raise ValueError("A vector can't be zero")
        super().__init__(x, y, z)

    def dot_product(self, other: "Vector") -> float:
        return self.x * other.x + self.y * other.y + self.z * other.z

    def squared_length(self) -> float:
        return self.x * self.x + self.y * self.y + self.z * self.z

    def length(self) -> float:
        return math.sqrt(self.squared_length())

    def scale(self, number: float) -> "Vector":
        return Vector(self.x * number, self.y * number, self.z * number)

    def normalize(self) -> "Vector":
        length = self.length()
        return Vector(self.x / length, self.y / length, self.z / length)

    def cross_product(self, other: "Vector") -> "Vector":
        return Vector(self.y * other.z - self.z * other.y,
                      self.z * other.x - self.x * other.z,
                      self.x * other.y - self.y * other.x)
