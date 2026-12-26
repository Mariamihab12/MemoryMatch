
import tkinter as tk
from tkinter import messagebox
from gui.game_screen import GameScreen

window = tk.Tk()
window.title("Memory Match")
window.geometry("900x850")
window.resizable(True, True)
window.configure(bg="#2C3E50")

player_name = ""


def clear_screen():
    for widget in window.winfo_children():
        widget.destroy()


def show_main_menu():
    clear_screen()

    title_label = tk.Label(
        window,
        text="Memory Match",
        font=("Arial", 28, "bold"),
        bg="#2C3E50",
        fg="white"
    )
    title_label.pack(pady=80)

    start_button = tk.Button(
        window,
        text="Start Game",
        font=("Arial", 16),
        command=show_name_screen
    )
    start_button.pack(pady=10)

    exit_button = tk.Button(
        window,
        text="Exit",
        font=("Arial", 16),
        command=window.destroy
    )
    exit_button.pack(pady=10)


def show_name_screen():
    clear_screen()

    title_label = tk.Label(
        window,
        text="Enter Your Name",
        font=("Arial", 24, "bold"),
        bg="#2C3E50",
        fg="white"
    )
    title_label.pack(pady=60)

    name_entry = tk.Entry(
        window,
        font=("Arial", 16),
        justify="center"
    )
    name_entry.pack(pady=15)

    continue_button = tk.Button(
        window,
        text="Continue",
        font=("Arial", 16),
        command=lambda: validate_name(name_entry)
    )
    continue_button.pack(pady=20)


def validate_name(name_entry):
    global player_name

    player_name = name_entry.get().strip()

    if player_name == "":
        messagebox.showwarning(
            "Invalid Name",
            "Please enter your name."
        )
        return

    show_difficulty_screen()


def show_difficulty_screen():
    clear_screen()

    title_label = tk.Label(
        window,
        text=f"Welcome, {player_name}!",
        font=("Arial", 24, "bold"),
        bg="#2C3E50",
        fg="white"
    )
    title_label.pack(pady=40)

    instruction_label = tk.Label(
        window,
        text="Choose Difficulty",
        font=("Arial", 18),
        bg="#2C3E50",
        fg="white"
    )
    instruction_label.pack(pady=15)

    easy_button = tk.Button(
        window,
        text="Easy (3 x 4)",
        font=("Arial", 16),
        command=lambda: start_difficulty("Easy", 3, 4)
    )
    easy_button.pack(pady=8)

    medium_button = tk.Button(
        window,
        text="Medium (4 x 4)",
        font=("Arial", 16),
        command=lambda: start_difficulty("Medium", 4, 4)
    )
    medium_button.pack(pady=8)

    hard_button = tk.Button(
        window,
        text="Hard (4 x 6)",
        font=("Arial", 16),
        command=lambda: start_difficulty("Hard", 4, 6)
    )
    hard_button.pack(pady=8)




    def start_difficulty(level, rows, cols):
        GameScreen(window, player_name, level, rows, cols, show_main_menu)
    
show_main_menu()

window.mainloop()

