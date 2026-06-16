import tkinter as tk

SQUARE_SIZE = 70
BOARD_SIZE = SQUARE_SIZE * 8

LIGHT = "#F0D9B5"
DARK = "#B58863"

root = tk.Tk()
root.title("Chess Board")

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
