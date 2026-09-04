import tkinter as tk
from PIL import Image, ImageTk
from start_page import show_start_page
from profile_age import load_profile, show_profile_form, show_welcome_screen
import pygame
import threading

LEVELS_BACKGROUND = "prof_back.jpg"  # Your levels page background

# Initialize pygame mixer for sound
pygame.mixer.init()
click_sound = pygame.mixer.Sound("sounds/click.mp3")

def play_click_sound():
    click_sound.play()

# Load game by difficulty
def launch_game(level):
    import os
    os.environ["GAME_LEVEL"] = level
    os.system("python memory_game.py")

# Helper to set background
def set_background(canvas, path, width, height):
    try:
        img = Image.open(path).resize((width, height))
        bg = ImageTk.PhotoImage(img)
        canvas.bg = bg
        canvas.create_image(0, 0, anchor="nw", image=bg)
    except Exception as e:
        print(f"Background load error: {e}")
        canvas.configure(bg="gray")

def run_app():
    root = tk.Tk()
    root.title("Memory Game Launcher")
    root.geometry("1290x900")
    root.resizable(False, False)

    canvas = tk.Canvas(root, width=1290, height=900)
    canvas.pack(fill="both", expand=True)

    def after_start():
        if load_profile():
            show_welcome_screen(root, canvas, after_profile_done)
        else:
            show_profile_form(root, canvas, after_profile_done)

    def after_profile_done():
        show_level_page(root, canvas)

    def show_level_page(root, canvas):
        canvas.delete("all")
        set_background(canvas, LEVELS_BACKGROUND, 1290, 900)

        canvas.create_text(645, 200, text="Select Level", font=("Arial", 30, "bold"), fill="white")

        button_style = {
            "font": ("Arial", 16),
            "width": 20,
            "height": 2,
            "bg": "#aad3df",
            "activebackground": "#7cbfd6",
            "bd": 0,
            "highlightthickness": 2,
        }

        def on_button_click(level):
            threading.Thread(target=play_click_sound).start()
            root.after(200, lambda: start_game(level))

        easy_btn = tk.Button(root, text="EASY (4x4)", command=lambda: on_button_click("easy"), **button_style)
        medium_btn = tk.Button(root, text="MEDIUM (6x6)", command=lambda: on_button_click("medium"), **button_style)
        hard_btn = tk.Button(root, text="HARD (8x8)", command=lambda: on_button_click("hard"), **button_style)

        canvas.create_window(645, 300, window=easy_btn)
        canvas.create_window(645, 380, window=medium_btn)
        canvas.create_window(645, 460, window=hard_btn)

    def start_game(level):
        root.destroy()
        launch_game(level)

    show_start_page(root, canvas, after_start)
    root.mainloop()

if __name__ == "__main__":
    run_app()