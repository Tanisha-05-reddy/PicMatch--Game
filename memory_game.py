import tkinter as tk
from tkinter import messagebox
import random
from PIL import Image, ImageTk
import os

ASSETS_PATH = "assets"
CARD_SIZE = 67

# Get level from environment
level = os.getenv("GAME_LEVEL", "easy").lower()

# Set grid size based on level
if level == "easy":
    GRID_SIZE = 4
elif level == "medium":
    GRID_SIZE = 6
elif level == "hard":
    GRID_SIZE = 8
else:
    GRID_SIZE = 4  # fallback

def load_images():
    needed_pairs = (GRID_SIZE * GRID_SIZE) // 2
    images = []
    for i in range(1, needed_pairs + 1):
        img_path = os.path.join(ASSETS_PATH, f"img{i}.png")
        if not os.path.exists(img_path):
            raise FileNotFoundError(f"Missing image: {img_path}")
        img = Image.open(img_path)
        img = img.resize((CARD_SIZE, CARD_SIZE))
        images.append(ImageTk.PhotoImage(img))
    back_img = Image.open(os.path.join(ASSETS_PATH, "ori.png"))
    back_img = back_img.resize((CARD_SIZE, CARD_SIZE))
    back_img = ImageTk.PhotoImage(back_img)
    return images, back_img

class GameControls:
    def __init__(self, parent, game):
        self.game = game

        self.restart_btn = tk.Button(parent, text="Restart", command=self.restart_game)
        self.restart_btn.grid(row=0, column=0, padx=5)

        self.pause_btn = tk.Button(parent, text="Pause", command=self.pause_game)
        self.pause_btn.grid(row=0, column=1, padx=5)

        self.quit_btn = tk.Button(parent, text="Quit", command=parent.quit)
        self.quit_btn.grid(row=0, column=2, padx=5)

    def restart_game(self):
        self.game.restart_game()
        self.pause_btn.config(text="Pause")

    def pause_game(self):
        if self.game.is_paused:
            self.game.resume_game()
            self.pause_btn.config(text="Pause")
        else:
            self.game.pause_game()
            self.pause_btn.config(text="Resume")

class GameTimer:
    def __init__(self, label):
        self.label = label
        self.time_elapsed = 0
        self.running = False

    def start(self):
        if not self.running:
            self.running = True
            self.update()

    def stop(self):
        self.running = False

    def reset(self):
        self.time_elapsed = 0
        self.label.config(text="Time: 0s")

    def update(self):
        if self.running:
            self.time_elapsed += 1
            self.label.config(text=f"Time: {self.time_elapsed}s")
            self.label.after(1000, self.update)

    def get_time(self):
        return self.time_elapsed

class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title(f"Memory Puzzle Game - {level.capitalize()} Level")
        self.images, self.back_img = load_images()  
        self.tiles = []
        self.first = None
        self.locked = False
        self.moves = 0
        self.is_paused = False

        try:
            bg_img = Image.open(os.path.join(ASSETS_PATH, "main_back.jpg"))
            bg_img = bg_img.resize((1290, 900))
            self.bg_photo = ImageTk.PhotoImage(bg_img)
        except Exception as e:
            self.bg_photo = None
            print("Background image load failed:", e)

        self.canvas = tk.Canvas(root, width=1290, height=900)
        self.canvas.pack(fill="both", expand=True)

        if self.bg_photo:
            self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        self.container = tk.Frame(self.canvas, bg="white")
        self.container.place(relx=0.5, rely=0.5, anchor="center")

        self.game_frame = tk.Frame(self.container, bg="")
        self.game_frame.pack()

        self.info_frame = tk.Frame(self.container, bg="")
        self.info_frame.pack(pady=10)

        self.timer_label = tk.Label(self.info_frame, text="Time: 0s", font=("Arial", 12), bg="white")
        self.timer_label.pack(side="left", padx=10)

        self.moves_label = tk.Label(self.info_frame, text="Moves: 0", font=("Arial", 12), bg="white")
        self.moves_label.pack(side="left", padx=10)

        self.controls_frame = tk.Frame(self.container, bg="")
        self.controls_frame.pack(pady=10)
        self.controls = GameControls(self.controls_frame, self)

        self.timer = GameTimer(self.timer_label)
        self.timer.start()

        self.create_game()

    def create_game(self):
        image_pairs = self.images * 2
        random.shuffle(image_pairs)

        self.tiles = [[{
            "image": image_pairs[row * GRID_SIZE + col],
            "button": None,
            "revealed": False,
            "matched": False
        } for col in range(GRID_SIZE)] for row in range(GRID_SIZE)]

        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                btn = tk.Button(self.game_frame, image=self.back_img,
                                command=lambda r=row, c=col: self.reveal_tile(r, c))
                btn.grid(row=row, column=col)
                btn.image = self.back_img
                self.tiles[row][col]["button"] = btn

    def reset_game(self):
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                self.tiles[row][col]["button"].destroy()

        self.first = None
        self.moves = 0
        self.moves_label.config(text="Moves: 0")
        self.locked = False
        self.is_paused = False
        self.create_game()

    def restart_game(self):
        self.timer.reset()
        self.reset_game()
        self.timer.start()
        self.is_paused = False

    def pause_game(self):
        self.timer.stop()
        self.is_paused = True

    def resume_game(self):
        self.timer.start()
        self.is_paused = False

    def reveal_tile(self, row, col):
        if self.locked or self.is_paused:
            return
        tile = self.tiles[row][col]
        if tile["revealed"] or tile["matched"]:
            return

        tile["button"].config(image=tile["image"])
        tile["revealed"] = True

        if not self.first:
            self.first = (row, col)
        else:
            self.moves += 1
            self.moves_label.config(text=f"Moves: {self.moves}")
            r1, c1 = self.first
            r2, c2 = row, col
            tile1 = self.tiles[r1][c1]
            tile2 = self.tiles[r2][c2]
            self.first = None
            if tile1["image"] == tile2["image"]:
                tile1["matched"] = True
                tile2["matched"] = True
                self.check_win()
            else:
                self.locked = True
                self.root.after(1000, lambda: self.hide_tiles(r1, c1, r2, c2))

    def hide_tiles(self, r1, c1, r2, c2):
        self.tiles[r1][c1]["button"].config(image=self.back_img)
        self.tiles[r2][c2]["button"].config(image=self.back_img)
        self.tiles[r1][c1]["revealed"] = False
        self.tiles[r2][c2]["revealed"] = False
        self.locked = False

    def check_win(self):
        for row in self.tiles:
            for tile in row:
                if not tile["matched"]:
                    return
        self.timer.stop()
        messagebox.showinfo("Congratulations",
                            f"You matched all pairs!\nTime: {self.timer.get_time()}s\nMoves: {self.moves}")

if __name__ == "__main__":
    root = tk.Tk()
    game = MemoryGame(root)
    root.mainloop()