from typing import List

from geo_objects.geometries.plane import Plane
from geo_objects.geometries.polygon import Polygon
from geo_objects.primitives.point import Point


class Triangle(Polygon):
    def __init__(self, vertices: List[Point], plane: Plane):
        if len(vertices) != 3:
            raise ValueError('The triangle must have exactly 3 vertices.')
        super().__init__(vertices, plane)
