import random
import tkinter as tk

CELL_SIZE = 30
COLUMNS = 10
ROWS = 20
WIDTH = CELL_SIZE * COLUMNS
HEIGHT = CELL_SIZE * ROWS
UPDATE_DELAY = 500

SHAPES = [
    [[1, 1, 1, 1]],
    [[1, 1], [1, 1]],
    [[0, 1, 0], [1, 1, 1]],
    [[1, 0, 0], [1, 1, 1]],
    [[0, 0, 1], [1, 1, 1]],
    [[1, 1, 0], [0, 1, 1]],
    [[0, 1, 1], [1, 1, 0]],
]
COLORS = [
    "cyan",
    "yellow",
    "magenta",
    "orange",
    "blue",
    "green",
    "red",
]


def rotate(shape):
    return [list(row) for row in zip(*shape[::-1])]


class Tetromino:
    def __init__(self, shape=None):
        index = random.randrange(len(SHAPES)) if shape is None else shape
        self.index = index
        self.shape = SHAPES[index]
        self.color = COLORS[index]
        self.x = COLUMNS // 2 - len(self.shape[0]) // 2
        self.y = 0

    def rotated(self):
        return rotate(self.shape)

    def rotate(self):
        self.shape = self.rotated()

    def cells(self):
        for row_index, row in enumerate(self.shape):
            for col_index, filled in enumerate(row):
                if filled:
                    yield self.x + col_index, self.y + row_index


class TetrisGame:
    def __init__(self, root):
        self.root = root
        root.title("俄罗斯方块")
        self.canvas = tk.Canvas(root, width=WIDTH + 150, height=HEIGHT, bg="black")
        self.canvas.pack()

        self.score = 0
        self.board = [[None for _ in range(COLUMNS)] for _ in range(ROWS)]
        self.active = None
        self.next_piece = Tetromino()
        self.running = True
        self.speed = UPDATE_DELAY

        root.bind("<Left>", lambda event: self.move(-1, 0))
        root.bind("<Right>", lambda event: self.move(1, 0))
        root.bind("<Down>", lambda event: self.move(0, 1))
        root.bind("<Up>", lambda event: self.rotate())
        root.bind("<space>", lambda event: self.hard_drop())

        self.spawn_piece()
        self.draw()
        self.tick()

    def spawn_piece(self):
        self.active = self.next_piece
        self.next_piece = Tetromino()
        self.active.x = COLUMNS // 2 - len(self.active.shape[0]) // 2
        self.active.y = 0
        if not self.can_place(self.active, dx=0, dy=0):
            self.running = False
            self.draw_game_over()

    def can_place(self, piece, dx=0, dy=0, shape=None):
        shape = shape or piece.shape
        for row_index, row in enumerate(shape):
            for col_index, filled in enumerate(row):
                if not filled:
                    continue
                x = piece.x + col_index + dx
                y = piece.y + row_index + dy
                if x < 0 or x >= COLUMNS or y < 0 or y >= ROWS:
                    return False
                if self.board[y][x] is not None:
                    return False
        return True

    def move(self, dx, dy):
        if not self.running:
            return
        if self.can_place(self.active, dx=dx, dy=dy):
            self.active.x += dx
            self.active.y += dy
            self.draw()
        elif dy == 1:
            self.lock_piece()

    def rotate(self):
        if not self.running:
            return
        new_shape = self.active.rotated()
        if self.can_place(self.active, shape=new_shape):
            self.active.shape = new_shape
            self.draw()

    def hard_drop(self):
        if not self.running:
            return
        while self.can_place(self.active, dy=1):
            self.active.y += 1
        self.lock_piece()
        self.draw()

    def lock_piece(self):
        for x, y in self.active.cells():
            if 0 <= y < ROWS and 0 <= x < COLUMNS:
                self.board[y][x] = self.active.color
        self.clear_lines()
        self.spawn_piece()
        self.draw()

    def clear_lines(self):
        complete_rows = [row for row in range(ROWS) if all(self.board[row][col] is not None for col in range(COLUMNS))]
        for row in complete_rows:
            del self.board[row]
            self.board.insert(0, [None for _ in range(COLUMNS)])
        if complete_rows:
            self.score += 100 * len(complete_rows)
            self.speed = max(100, self.speed - 20 * len(complete_rows))

    def tick(self):
        if not self.running:
            return
        if self.can_place(self.active, dy=1):
            self.active.y += 1
        else:
            self.lock_piece()
        self.draw()
        self.root.after(self.speed, self.tick)

    def draw(self):
        self.canvas.delete("all")
        self.draw_board()
        self.draw_piece(self.active)
        self.draw_next_piece()
        self.draw_score()

    def draw_board(self):
        for row in range(ROWS):
            for col in range(COLUMNS):
                color = self.board[row][col]
                self.draw_cell(col, row, color)

    def draw_piece(self, piece):
        for x, y in piece.cells():
            self.draw_cell(x, y, piece.color)

    def draw_cell(self, col, row, color):
        x1 = col * CELL_SIZE
        y1 = row * CELL_SIZE
        x2 = x1 + CELL_SIZE
        y2 = y1 + CELL_SIZE
        fill = color if color else "#111"
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=fill, outline="#222")

    def draw_next_piece(self):
        x0 = WIDTH + 20
        y0 = 20
        self.canvas.create_text(x0 + 50, y0, text="下一个", fill="white", font=("Arial", 14))
        for row_index, row in enumerate(self.next_piece.shape):
            for col_index, filled in enumerate(row):
                if filled:
                    x1 = x0 + col_index * CELL_SIZE
                    y1 = y0 + 30 + row_index * CELL_SIZE
                    x2 = x1 + CELL_SIZE
                    y2 = y1 + CELL_SIZE
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill=self.next_piece.color, outline="#222")

    def draw_score(self):
        self.canvas.create_text(WIDTH + 75, HEIGHT - 80, text=f"得分: {self.score}", fill="white", font=("Arial", 14))
        self.canvas.create_text(WIDTH + 75, HEIGHT - 50, text="← →: 移动", fill="white", font=("Arial", 10))
        self.canvas.create_text(WIDTH + 75, HEIGHT - 30, text="↑: 旋转", fill="white", font=("Arial", 10))
        self.canvas.create_text(WIDTH + 75, HEIGHT - 10, text="空格: 立即落下", fill="white", font=("Arial", 10))

    def draw_game_over(self):
        self.canvas.create_text(WIDTH // 2, HEIGHT // 2, text="游戏结束", fill="red", font=("Arial", 32, "bold"))
        self.canvas.create_text(WIDTH // 2, HEIGHT // 2 + 40, text=f"最终得分: {self.score}", fill="white", font=("Arial", 18))


if __name__ == "__main__":
    root = tk.Tk()
    TetrisGame(root)
    root.mainloop()
