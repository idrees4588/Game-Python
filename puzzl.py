import tkinter as tk
import random

SIZE = 4  # 4x4 grid
TILE_SIZE = 80
WIDTH = HEIGHT = SIZE * TILE_SIZE

class PuzzleGame:
    def __init__(self, master):
        self.master = master
        self.master.title('Sliding Puzzle Game')
        self.canvas = tk.Canvas(master, width=WIDTH, height=HEIGHT, bg='white')
        self.canvas.pack()
        self.tiles = list(range(1, SIZE*SIZE)) + [None]
        self.shuffle_tiles()
        self.draw()
        self.canvas.bind('<Button-1>', self.click)

    def shuffle_tiles(self):
        while True:
            random.shuffle(self.tiles)
            if self.is_solvable() and not self.is_solved():
                break

    def is_solvable(self):
        inv_count = 0
        arr = [t for t in self.tiles if t is not None]
        for i in range(len(arr)):
            for j in range(i+1, len(arr)):
                if arr[i] > arr[j]:
                    inv_count += 1
        empty_row = self.tiles.index(None) // SIZE
        if SIZE % 2 == 1:
            return inv_count % 2 == 0
        else:
            return (inv_count + empty_row) % 2 == 1

    def is_solved(self):
        return self.tiles == list(range(1, SIZE*SIZE)) + [None]

    def draw(self):
        self.canvas.delete('all')
        # Draw hint: solved state as faded numbers in the background
        for i in range(1, SIZE*SIZE):
            x = ((i-1) % SIZE) * TILE_SIZE
            y = ((i-1) // SIZE) * TILE_SIZE
            self.canvas.create_text(x+TILE_SIZE//2, y+TILE_SIZE//2, text=str(i), font=('Arial', 24), fill='#cccccc')
        # Draw current tiles
        for i, tile in enumerate(self.tiles):
            x = (i % SIZE) * TILE_SIZE
            y = (i // SIZE) * TILE_SIZE
            if tile is not None:
                self.canvas.create_rectangle(x, y, x+TILE_SIZE, y+TILE_SIZE, fill='skyblue', outline='black')
                self.canvas.create_text(x+TILE_SIZE//2, y+TILE_SIZE//2, text=str(tile), font=('Arial', 24, 'bold'), fill='black')
            else:
                self.canvas.create_rectangle(x, y, x+TILE_SIZE, y+TILE_SIZE, fill='white', outline='black')
        if self.is_solved():
            self.canvas.create_text(WIDTH//2, HEIGHT//2, text='Solved!', fill='green', font=('Arial', 32, 'bold'))

    def click(self, event):
        if self.is_solved():
            return
        col = event.x // TILE_SIZE
        row = event.y // TILE_SIZE
        idx = row * SIZE + col
        empty_idx = self.tiles.index(None)
        if self.is_adjacent(idx, empty_idx):
            self.tiles[empty_idx], self.tiles[idx] = self.tiles[idx], self.tiles[empty_idx]
            self.draw()

    def is_adjacent(self, idx1, idx2):
        row1, col1 = divmod(idx1, SIZE)
        row2, col2 = divmod(idx2, SIZE)
        return (abs(row1 - row2) == 1 and col1 == col2) or (abs(col1 - col2) == 1 and row1 == row2)

if __name__ == '__main__':
    root = tk.Tk()
    game = PuzzleGame(root)
    root.mainloop()
