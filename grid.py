def draw_grid(pen, size=20):
    """Draw a coordinate grid from 0 to size with an existing Turtle."""
    pen.penup()
    pen.pencolor("lightgray")
    pen.pensize(1)

    for x in range(size + 1):
        pen.goto(x, 0)
        pen.pendown()
        pen.goto(x, size)
        pen.penup()

    for y in range(size + 1):
        pen.goto(0, y)
        pen.pendown()
        pen.goto(size, y)
        pen.penup()

    pen.pencolor("black")
    pen.pensize(2)
    pen.goto(size, 0)
    pen.pendown()
    pen.goto(0, 0)
    pen.goto(0, size)
    pen.penup()

    label_font = ("Arial", 8, "normal")
    for x in range(0, size + 1, 5):
        pen.goto(x, -0.5)
        pen.write(str(x), align="center", font=label_font)

    for y in range(5, size + 1, 5):
        pen.goto(-0.15, y - 0.15)
        pen.write(str(y), align="right", font=label_font)
