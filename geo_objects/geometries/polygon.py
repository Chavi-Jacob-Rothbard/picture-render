from argparse import ArgumentError
from typing import List, Tuple, Generator

from geo_objects.geometries.geometry import Geometry
from geo_objects.geometries.plane import Plane
from geo_objects.primitives.point import Point
from geo_objects.primitives.ray import Ray
from geo_objects.primitives.vector import Vector


class Polygon(Geometry):
    def __init__(self, vertices: List[Point], plane: Plane) -> None:
        self.assert_vertices_in_plane(vertices, plane)
        self.assert_all_points_adds_value(vertices)
        self._vertices = vertices
        self._plane = plane

    @staticmethod
    def assert_vertices_in_plane(vertices: List[Point], plane: Plane) -> None:
        for vertice in vertices:
            if not plane.is_point_on_plane(vertice):
                raise ValueError("All vertices must be on the plane.")


    @staticmethod
    def assert_point_adds_value(pair_vertices: Tuple[Point, Point], vertice: Point):
        v1 = (pair_vertices[0] - pair_vertices[1]).normalize()
        v2 = (pair_vertices[0] - vertice).normalize()
        if v1 == v2 or v1 == v2.scale(-1):
            raise ValueError("Each point mustn't be on the same line of 2 other points.")


    @classmethod
    def assert_all_points_adds_value(cls, vertices: List[Point]) -> None:
        for vertice in vertices:
            for pair_vertices in cls.get_all_pair_points(vertices):
                if vertice not in pair_vertices:
                    cls.assert_point_adds_value(pair_vertices, vertice)


    @staticmethod
    def get_all_pair_points(vertices: List[Point]) -> Generator[Tuple[Point, Point]]:
        for index1 in range(len(vertices)):
            for index2 in range(index1 + 1, len(vertices)):
                yield vertices[index1], vertices[index2]


    @staticmethod
    def is_coordinate_in_polygon(coordinate_to_check: float, coordinates: List[float]) -> bool:
        j = (any(map(lambda w: w <= coordinate_to_check, coordinates)) and
                any(map(lambda w: w >= coordinate_to_check, coordinates)))
        print(j)
        return j

    def is_point_in_polygon(self, point: Point) -> bool:
        x = [vertice.x for vertice in self._vertices]
        y = [vertice.y for vertice in self._vertices]
        z = [vertice.z for vertice in self._vertices]
        return (self.is_coordinate_in_polygon(point.x, x) and
                self.is_coordinate_in_polygon(point.y, y) and
                self.is_coordinate_in_polygon(point.z, z))

    def get_normal(self, point: Point) -> Vector:
        if not self.is_point_in_polygon(point):
            raise ValueError("The point isn't in the polygon.")
        return self._plane.get_normal(point)

    def find_intersections(self, ray: Ray) -> List[Point]:
        plane_intersections = self._plane.find_intersections(ray)
        if not plane_intersections or not self.is_point_in_polygon(plane_intersections[0]):
            return []
        return plane_intersections
