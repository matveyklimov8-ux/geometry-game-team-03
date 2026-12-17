import unittest
from unittest.mock import Mock, call

from geometry import Point
from graphical_point import GraphicalPoint


class TestGraphicalPoint(unittest.TestCase):
    def test_inheritance_and_coordinates(self):
        point = GraphicalPoint(3, 4)
        self.assertIsInstance(point, Point)
        self.assertEqual((point.x, point.y), (3, 4))

    def test_inherited_distances(self):
        point = GraphicalPoint(3, 4)
        self.assertAlmostEqual(point.distance(0, 0), 5)
        self.assertAlmostEqual(point.distance_from_point(Point(0, 0)), 5)

    def test_inside_rectangle(self):
        point = GraphicalPoint(3, 4)
        self.assertTrue(point.falls_in_rectangle((0, 0), (5, 6)))
        self.assertFalse(point.falls_in_rectangle((3, 0), (5, 6)))

    def test_default_and_custom_color(self):
        self.assertEqual(GraphicalPoint(3, 4).color, "green")
        self.assertEqual(GraphicalPoint(3, 4, "red").color, "red")

    def test_draw_uses_supplied_pen(self):
        pen = Mock()
        GraphicalPoint(3, 4, "red").draw(pen)
        self.assertEqual(
            pen.mock_calls,
            [call.penup(), call.goto(3, 4), call.dot(10, "red")],
        )
