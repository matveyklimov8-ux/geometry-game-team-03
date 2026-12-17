from geometry import Point


class GraphicalPoint(Point):
    def __init__(self, x, y, color="green"):
        super().__init__(x, y)
        self.color = color

    def draw(self, pen):
        pen.penup()
        pen.goto(self.x, self.y)
        pen.dot(10, self.color)
