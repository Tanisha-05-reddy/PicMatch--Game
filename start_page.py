import tkinter as tk
from PIL import Image, ImageTk
import pygame
import threading

# Load sounds once
pygame.mixer.init()
pygame.mixer.music.load("sounds/background.mp3")
click_sound = pygame.mixer.Sound("sounds/click.mp3")

def play_music():
    pygame.mixer.music.play(-1)

def show_start_page(root, canvas, on_continue):
    # Start music only once
    if not pygame.mixer.music.get_busy():
        threading.Thread(target=play_music, daemon=True).start()

    # Clear canvas
    canvas.delete("all")

    # Load background image
    try:
        bg_image = Image.open("background.jpg").resize((1290, 900))
        bg_photo = ImageTk.PhotoImage(bg_image)
        canvas.bg = bg_photo  # prevent garbage collection
        canvas.create_image(0, 0, anchor="nw", image=bg_photo)
    except Exception as e:
        print(f"Error loading background: {e}")
        canvas.configure(bg="gray")

    #Title Label
    title_label = tk.Label(root,text ="MEMORY GAME",font=("Georgia",42,"bold"))
    canvas.create_window(645,250,window=title_label)

    
    # Start Button
    def on_start():
        click_sound.play()
        on_continue()  # Notify main.py to continue

    start_button = tk.Button(
        root,
        text="START",
        font=("Arial", 18),
        bg="#e4e6e7",
        activebackground="#f9d2ea",
        command=on_start
    )
    canvas.create_window(645, 450, window=start_button)