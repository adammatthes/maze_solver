import time
import random

from cell import Cell

class Maze():
    def __init__(self, x1, y1, num_rows, num_cols, cell_size_x, cell_size_y, win=None, seed=None):
        self.x1 = x1
        self.y1 = y1
        self.num_rows = num_rows
        self.num_cols = num_cols
        self.cell_size_x = cell_size_x
        self.cell_size_y = cell_size_y
        self.__win = win
        self.__cells = []
        self.__create_cells()

        if seed is not None:
            random.seed(seed)


    def __create_cells(self):
        self.__cells = [[Cell(self.__win) for _ in range(self.num_rows)] for _ in range(self.num_cols)]
        if not self.__win:
            return
        for i in range(len(self.__cells)):
            for j in range(len(self.__cells[i])):
                self.__draw_cell(i, j)

    def __draw_cell(self, i, j):
        if not self.__win:
            return

        x1 = self.x1 + (i * self.cell_size_x)
        y1 = self.y1 + (j * self.cell_size_y)
        x2 = x1 + self.cell_size_x
        y2 = y1 + self.cell_size_y
        
        self.__cells[i][j].draw(x1, y1, x2, y2)
        self.__animate()

    def __animate(self):
        if not self.__win:
            return
        self.__win.redraw()
        time.sleep(0.01)

    def get_cell(self, x, y):
        if x < 0 or y < 0:
            return None
        try:
            return self.__cells[x][y]
        except IndexError:
            return None

    def _break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)
        
        self.__cells[self.num_cols - 1][self.num_rows - 1].has_bottom_wall = False
        self.__draw_cell(self.num_cols - 1, self.num_rows - 1)

    def __reset_cells_visited(self):
        for x in range(self.num_cols):
            for y in range(self.num_rows):
                self.__cells[x][y].visited = False

    def __break_walls_r(self, curr_x, curr_y):
        if curr_x >= self.num_cols or curr_y >= self.num_rows:
            return

        self.__cells[curr_x][curr_y].visited = True

        while True:
            to_visit = []

            directions = [(curr_x, curr_y - 1),
                          (curr_x + 1, curr_y),
                          (curr_x, curr_y + 1),
                          (curr_x - 1, curr_y)]
            
            for x, y in directions:
                if self.get_cell(x, y) and not self.__cells[x][y].visited:
                    to_visit.append((x, y))

            if not len(to_visit):
                if self.__win:
                    self.__draw_cell(curr_x, curr_y)
                return

            next_x, next_y = to_visit[random.randrange(0, len(to_visit))]
        
            up, right, down, left = [str(d) for d in directions]

            as_str = str((next_x, next_y))

            if as_str == up:
                self.__cells[curr_x][curr_y].has_top_wall = False
                self.__cells[next_x][next_y].has_bottom_wall = False
            elif as_str == right:
                self.__cells[curr_x][curr_y].has_right_wall = False
                self.__cells[next_x][next_y].has_left_wall = False
            elif as_str == down:
                self.__cells[curr_x][curr_y].has_bottom_wall = False
                self.__cells[next_x][next_y].has_top_wall = False
            elif as_str == left:
                self.__cells[curr_x][curr_y].has_left_wall = False
                self.__cells[next_x][next_y].has_right_wall = False
            else:
                print("Something went wrong matching direction to break walls")
                print((curr_x, cuur_y), (next_x, next_y))

            if self.__win:
                self.__draw_cell(curr_x, curr_y)
                self.__draw_cell(next_x, next_y)
            self.__break_walls_r(next_x, next_y)

    def solve(self):
        start = (0, 0)
        end = (self.num_cols - 1, self.num_rows - 1)

        queue = [start]
        path = {start: None}
        prev = None

        while queue:
            curr = queue.pop(0)
            self.__cells[curr[0]][curr[1]].visited = True
            
            if curr == end:
                print("End was found")
                break
            curr_x, curr_y = curr[0], curr[1]
            potential_neighbors = [(curr_x, curr_y - 1),
                                    (curr_x + 1, curr_y),
                                    (curr_x, curr_y + 1),
                                    (curr_x - 1, curr_y)]

            for n in potential_neighbors:
                candidate = self.get_cell(*n)
                if not candidate:
                    continue
                dx, dy = n[0] - curr[0], n[1] - curr[1]
                curr_cell = self.get_cell(curr[0], curr[1])
                if dx and dy:
                    continue
                if dx not in range(-1,2) or dy not in range(-1,2):
                    continue
                if dx:
                    if (dx == -1 and curr_cell.has_left_wall) or (dx == 1 and curr_cell.has_right_wall):
                        continue
                if dy:
                    if (dy == -1 and curr_cell.has_top_wall) or (dy == 1 and curr_cell.has_bottom_wall):
                        continue
                if not candidate.visited and n not in queue and n not in path:
                    #print(f"Enqueued path[{n}] = {curr}")
                    queue.append(n)
                    path[n] = curr

            prev = curr

        if end not in path:
            print("End was not found")
            return False


        path_for_drawing = {}
        curr = end
        seen = set()
        while curr != start:
            if curr in seen:
                print(curr, "was previously seen. Cycle detected?")
            seen.add(curr)
            src = path[curr]
            dest = curr
            path_for_drawing[src] = dest
            curr = src

        curr = start
        while curr != end:
            src = curr
            dest = path_for_drawing[src]
            src_cell = self.get_cell(*src)
            dest_cell = self.get_cell(*dest)

            src_cell.draw_move(dest_cell)
            print("drawing from", src, "to", dest)
            self.__animate()
            
            curr = dest

        return True



