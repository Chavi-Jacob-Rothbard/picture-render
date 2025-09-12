from geo_objects.primitives.point import Point
from geo_objects.primitives.vector import Vector


class Ray:
    def __init__(self, p0: Point, direction: Vector) -> None:
        self.p0 = p0
        self.direction = direction

    def __eq__(self, other: "Ray"):
        return self.p0 == other.p0 and self.direction == other.direction

    def __str__(self) -> str:
        return (f'p0: {self.p0.__str__()}\n'
                f'direction: {self.direction.__str__()}')
    