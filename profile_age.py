import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import json
import os

# === CONFIGURATION ===
PROFILE_FILE = "profile.json"
BACKGROUND_IMAGE = "prof_back.jpg"

# === SAVE/LOAD PROFILE ===
def save_profile(name, age):
    with open(PROFILE_FILE, "w") as f:
        json.dump({"name": name, "age": age}, f)

def load_profile():
    if os.path.exists(PROFILE_FILE):
        with open(PROFILE_FILE, "r") as f:
            return json.load(f)
    return None

# === SET BACKGROUND ===
def set_background(canvas, path, width, height):
    img = Image.open(path).resize((width, height))
    bg = ImageTk.PhotoImage(img)
    canvas.bg = bg  # prevent image garbage collection
    canvas.create_image(0, 0, anchor="nw", image=bg)

# === SHOW PROFILE FORM ===
def show_profile_form(root, canvas, on_done):
    canvas.delete("all")
    set_background(canvas, BACKGROUND_IMAGE, 1290, 900)

    font_label = ("Verdana", 14)
    font_entry = ("Verdana", 12)

    name_label = tk.Label(root, text="Enter your name:", font=font_label, bg="SystemButtonFace")
    name_entry = tk.Entry(root, font=font_entry)

    age_label = tk.Label(root, text="Enter your age:", font=font_label, bg="SystemButtonFace")
    age_entry = tk.Entry(root, font=font_entry)

    def on_save():
        name = name_entry.get().strip()
        age = age_entry.get().strip()
        if not name or not age.isdigit() or not (0 < int(age) < 120):
            messagebox.showerror("Invalid Input", "Please enter a valid name and age (1–119).")
            return
        save_profile(name, int(age))
        messagebox.showinfo("Saved", f"Welcome, {name}!")
        on_done()  # Notify main to continue

    save_button = tk.Button(root, text="Save Profile", font=("Impact", 14), command=on_save)

    canvas.create_window(645, 320, window=name_label)
    canvas.create_window(645, 350, window=name_entry)
    canvas.create_window(645, 390, window=age_label)
    canvas.create_window(645, 420, window=age_entry)
    canvas.create_window(645, 480, window=save_button)

# === SHOW WELCOME SCREEN ===
def show_welcome_screen(root, canvas, on_done):
    canvas.delete("all")
    set_background(canvas, BACKGROUND_IMAGE, 1290, 900)

    profile = load_profile()
    name = profile["name"] if profile else "Player"

    welcome_text = f"Welcome, {name}!!"
    canvas.create_text(645, 400, text=welcome_text, font=("Georgia", 28, "bold"), fill="white")

    start_button = tk.Button(
        root,
        text="CONTINUE",
        font=("Trebuchet MS", 16, "bold"),
        bg="#a8d7f2",
        activebackground="#86c5e4",
        bd=0,
        highlightthickness=2,
        command=on_done  # ← Calls back to main.py
    )
    canvas.create_window(645, 470, window=start_button)

    edit_button = tk.Button(
        root,
        text="Edit Profile",
        font=("Trebuchet MS", 14),
        bg="#f2b3b3",
        activebackground="#e48e8e",
        bd=0,
        highlightthickness=0,
        command=lambda: show_profile_form(root, canvas, on_done)
    )
    canvas.create_window(645, 520, window=edit_button)