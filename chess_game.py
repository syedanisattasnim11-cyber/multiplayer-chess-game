import tkinter as tk

SQUARE_SIZE = 70
BOARD_SIZE = SQUARE_SIZE * 8

LIGHT = "#F0D9B5"
DARK = "#B58863"

root = tk.Tk()
root.title("Week 2 - Chess Board")

canvas = tk.Canvas(root, width=BOARD_SIZE, height=BOARD_SIZE)
canvas.pack()

for row in range(8):
    for col in range(8):
        color = LIGHT if (row + col) % 2 == 0 else DARK

        x1 = col * SQUARE_SIZE
        y1 = row * SQUARE_SIZE
        x2 = x1 + SQUARE_SIZE
        y2 = y1 + SQUARE_SIZE

        canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="")

        if col == 0:
            canvas.create_text(x1 + 5, y1 + 5, text=str(8 - row), anchor="nw")

        if row == 7:
            canvas.create_text(
                x1 + SQUARE_SIZE - 5,
                y1 + SQUARE_SIZE - 5,
                text=chr(ord('a') + col),
                anchor="se"
            )

root.mainloop()
import tkinter as tk
import chess

SQUARE_SIZE = 70
BOARD_SIZE = SQUARE_SIZE * 8

LIGHT = "#F0D9B5"
DARK = "#B58863"

PIECES = {
    'P': '♙', 'N': '♘', 'B': '♗', 'R': '♖', 'Q': '♕', 'K': '♔',
    'p': '♟', 'n': '♞', 'b': '♝', 'r': '♜', 'q': '♛', 'k': '♚',
}

class ChessBoard:
    def __init__(self, root):
        self.root = root
        self.root.title("Week 3 - Chess Piece Initialization")

        self.board = chess.Board()

        self.canvas = tk.Canvas(root, width=BOARD_SIZE, height=BOARD_SIZE)
        self.canvas.pack()

        self.draw_board()

    def sq_to_xy(self, sq):
        col = chess.square_file(sq)
        row = chess.square_rank(sq)
        x = col * SQUARE_SIZE
        y = (7 - row) * SQUARE_SIZE
        return x, y

    def draw_board(self):
        for sq in chess.SQUARES:
            col = chess.square_file(sq)
            row = chess.square_rank(sq)

            x, y = self.sq_to_xy(sq)

            color = LIGHT if (col + row) % 2 == 0 else DARK

            self.canvas.create_rectangle(
                x, y,
                x + SQUARE_SIZE,
                y + SQUARE_SIZE,
                fill=color,
                outline=""
            )

        for sq in chess.SQUARES:
            piece = self.board.piece_at(sq)

            if piece:
                x, y = self.sq_to_xy(sq)

                symbol = PIECES[piece.symbol()]

                self.canvas.create_text(
                    x + SQUARE_SIZE // 2,
                    y + SQUARE_SIZE // 2,
                    text=symbol,
                    font=("Segoe UI Symbol", 36)
                )

root = tk.Tk()
app = ChessBoard(root)
root.mainloop()