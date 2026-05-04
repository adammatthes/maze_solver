from window import Window
from point import Point, Line
from cell import Cell
from maze import Maze

def main():
    win = Window(1600, 1200)
    
    #c1 = Cell(win)
    #c1.has_left_wall = False
    #c1.has_top_wall = False

    #c1.draw(Point(10, 10), Point(50, 50))

    #c2 = Cell(win)
    #c2.has_right_wall = False
    #c2.has_bottom_wall = False

    #c2.draw(Point(55, 55), Point(70, 70))

    #c3 = Cell(win)

    #c3.draw(100, 100, 110, 110)

    #c1.draw_move(c2)

    #c2.draw_move(c3, undo=True)


    m = Maze(1, 1, 20, 30, 10, 10, win, seed=0)
    m._break_entrance_and_exit()
    m._Maze__break_walls_r(0, 0)

    m._Maze__reset_cells_visited()
    m.solve()


    win.wait_for_close()





if __name__ == "__main__":
    main()
