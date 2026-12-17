import unittest
from unittest.mock import Mock, call

from geometry import Point, Rectangle
from graphical_rectangle import GraphicalRectangle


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