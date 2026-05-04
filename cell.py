from point import Point, Line

class Cell():
    def __init__(self, window=None):
        self.__win = window
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.visited = False
        self.__x1 = -1
        self.__x2 = -1
        self.__y1 = -1
        self.__y2 = -1

    def get_center(self):
        return Point((self.__x1 + self.__x2) // 2, (self.__y1 + self.__y2) // 2)

    def toggle_line_color(self, has_wall):
        return 'black' if has_wall else '#d9d9d9'

    def draw(self, *point_args, fill_color="black"):
        if len(point_args) == 2:
            point_1, point_2 = point_args
            self.__x1 = point_1.x
            self.__x2 = point_2.x
            self.__y1 = point_1.y
            self.__y2 = point_2.y
        elif len(point_args) == 4:
            x1, y1, x2, y2 = point_args
            self.__x1 = x1
            self.__x2 = x2
            self.__y1 = y1
            self.__y2 = y2
        else:
            raise ValueError("Incompatable arguments for drawing a Cell. Either use 4 integers or 2 Point objects")

        if not self.__win:
            return

        left_wall = Line(Point(self.__x1, self.__y1), Point(self.__x1, self.__y2))
        self.__win.draw_line(left_wall, self.toggle_line_color(self.has_left_wall))

        right_wall = Line(Point(self.__x2, self.__y1), Point(self.__x2, self.__y2))
        self.__win.draw_line(right_wall, self.toggle_line_color(self.has_right_wall))

        top_wall = Line(Point(self.__x1, self.__y1), Point(self.__x2, self.__y1))
        self.__win.draw_line(top_wall, self.toggle_line_color(self.has_top_wall))

        bottom_wall = Line(Point(self.__x1, self.__y2), Point(self.__x2, self.__y2))
        self.__win.draw_line(bottom_wall, self.toggle_line_color(self.has_bottom_wall))

    def draw_move(self, to_cell, undo=False):
        if not self.__win:
            return

        start = self.get_center()
        end = to_cell.get_center()

        draw_color = 'red' if not undo else 'gray'

        move = Line(start, end)
        self.__win.draw_line(move, draw_color)
