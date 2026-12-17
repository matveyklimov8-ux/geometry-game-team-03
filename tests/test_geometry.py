import unittest
from unittest.mock import Mock, call

from geometry import Point, Rectangle
from graphical_rectangle import GraphicalRectangle


class TestPoint(unittest.TestCase):
    def test_distance(self):
        point = Point(0, 0)
        self.assertAlmostEqual(point.distance(3, 4), 5)

    def test_distance_from_point(self):
        point1 = Point(0, 0)
        point2 = Point(3, 4)
        self.assertAlmostEqual(point1.distance_from_point(point2), 5)

    def test_inside_rectangle(self):
        point = Point(3, 4)
        self.assertTrue(point.falls_in_rectangle((0, 0), (5, 6)))

    def test_outside_rectangle(self):
        point = Point(7, 4)
        self.assertFalse(point.falls_in_rectangle((0, 0), (5, 6)))

    def test_point_on_boundary(self):
        point = Point(0, 4)
        self.assertFalse(point.falls_in_rectangle((0, 0), (5, 6)))


class TestRectangle(unittest.TestCase):
    def test_area(self):
        rectangle = Rectangle(Point(0, 0), Point(5, 6))
        self.assertEqual(rectangle.area(), 30)

    def test_area_crossing_both_axes(self):
        rectangle = Rectangle(Point(-3, -2), Point(2, 4))
        self.assertEqual(rectangle.area(), 30)


class TestGraphicalRectangle(unittest.TestCase):
    def setUp(self):
        self.rect = GraphicalRectangle(Point(3, 3), Point(15, 12), color="blue")

    def test_inheritance(self):
        self.assertIsInstance(self.rect, Rectangle)

    def test_area(self):
        self.assertEqual(self.rect.area(), 108)

    def test_color(self):
        self.assertEqual(self.rect.color, "blue")

    def test_draw_calls_pen_in_correct_order(self):
        pen = Mock()
        self.rect.draw(pen)

        expected_calls = [
            call.penup(),
            call.goto(3, 3),
            call.color("blue"),
            call.pensize(3),
            call.pendown(),
            call.goto(15, 3),
            call.goto(15, 12),
            call.goto(3, 12),
            call.goto(3, 3),
            call.penup(),
        ]
        self.assertEqual(pen.mock_calls, expected_calls)