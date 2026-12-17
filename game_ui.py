import turtle

from geometry import Point
from graphical_point import GraphicalPoint
from graphical_rectangle import GraphicalRectangle
from grid import draw_grid


class RectangleGameUI:
    def __init__(self, rectangle=None, points=None):
        self.screen = turtle.Screen()
        self.screen.title("Geometry Game")
        self.screen.setup(width=800, height=800)
        self.screen.setworldcoordinates(-1, -1, 21, 21)

        self.pen = turtle.Turtle()
        self.pen.hideturtle()
        self.pen.speed(0)
        self.pen.penup()

        # Прямоугольник и точки по умолчанию из задания (для проверки)
        self.rectangle = rectangle or GraphicalRectangle(
            Point(3, 3), Point(15, 12), color="blue"
        )
        raw_points = points or [(8, 9), (18, 8), (3, 7)]
        self.points = self._create_colored_points(raw_points)

    def _create_colored_points(self, raw_points):
        lower_left = self.rectangle.lowleft
        upper_right = self.rectangle.upright
        ll_coords = (lower_left.x, lower_left.y)
        ur_coords = (upper_right.x, upper_right.y)

        colored_points = []
        for item in raw_points:
            x, y = (item.x, item.y) if hasattr(item, "x") else item
            point = Point(x, y)
            color = (
                "green"
                if point.falls_in_rectangle(ll_coords, ur_coords)
                else "red"
            )
            colored_points.append(GraphicalPoint(x, y, color=color))
        return colored_points

    def draw_scene(self):
        draw_grid(self.pen)
        graphical_objects = [self.rectangle, *self.points]
        for obj in graphical_objects:
            obj.draw(self.pen)

    def run(self):
        self.draw_scene()
        self.screen.mainloop()