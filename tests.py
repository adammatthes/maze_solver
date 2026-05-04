import unittest

from maze import Maze
from cell import Cell
from point import Point

class TestCell(unittest.TestCase):
    def test_get_center(self):
        c = Cell()
        c.draw(0, 0, 10, 10)

        center = c.get_center()
        expected = Point(5, 5)

        self.assertEqual(center == expected, True)

class TestMaze(unittest.TestCase):
    def test_maze_create_cells(self):
        num_cols = 12
        num_rows = 10

        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(len(m1._Maze__cells), num_cols)

        self.assertEqual(len(m1._Maze__cells[0]), num_rows)

    def test_break_entrace_exit(self):
        num_cols = 10
        num_rows = 10

        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        
        top = m1.get_cell(0, 0)
        self.assertEqual(top.has_top_wall, True)
        
        bottom = m1.get_cell(m1.num_rows - 1, m1.num_cols - 1)
        self.assertEqual(bottom.has_bottom_wall, True)


        m1._break_entrance_and_exit()

        top = m1.get_cell(0, 0)
        self.assertEqual(top.has_top_wall, False)

        bottom = m1.get_cell(m1.num_rows - 1, m1.num_cols - 1)
        self.assertEqual(bottom.has_bottom_wall, False)

    def test_reset_visited(self):
        m1 = Maze(1, 1, 10, 10, 10, 10)
        m1._break_entrance_and_exit()
        m1._Maze__break_walls_r(0, 0)

        test_cell = m1.get_cell(5, 5)

        self.assertEqual(test_cell.visited, True)

        m1._Maze__reset_cells_visited()

        test_cell = m1.get_cell(5, 5)

        self.assertEqual(test_cell.visited, False)



if __name__ == "__main__":
    unittest.main()
