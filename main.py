
import tkinter as tk
from tkinter import messagebox

from gui.game_screen import GameScreen
from gui.leaderboard_screen import LeaderboardScreen


# Main window
window = tk.Tk()
window.title("Memory Match")
window.geometry("900x850")
window.resizable(True, True)
window.configure(bg="#2C3E50")


# Store player name
player_name = ""


def clear_screen():

    for widget in window.winfo_children():
        widget.destroy()


def show_main_menu():

    clear_screen()

    title_label = tk.Label(
        window,
        text="Memory Match",
        font=("Arial", 32, "bold"),
        bg="#2C3E50",
        fg="white"
    )
    title_label.pack(pady=50)

    # Start Game button
    start_button = tk.Button(
        window,
        text="Start Game",
        font=("Arial", 16),
        width=20,
        command=show_name_screen
    )
    start_button.pack(pady=15)

    # Leaderboard button
    leaderboard_button = tk.Button(
        window,
        text="Leaderboard",
        font=("Arial", 16),
        width=20,
        command=show_leaderboard
    )
    leaderboard_button.pack(pady=15)

    # Exit button
    exit_button = tk.Button(
        window,
        text="Exit",
        font=("Arial", 16),
        width=20,
        command=window.destroy
    )
    exit_button.pack(pady=15)


def show_leaderboard():

    LeaderboardScreen(window, show_main_menu)


def show_name_screen():

    clear_screen()

    title_label = tk.Label(
        window,
        text="Enter Your Name",
        font=("Arial", 24, "bold")
    )
    title_label.pack(pady=40)

    name_entry = tk.Entry(
        window,
        font=("Arial", 16),
        width=25
    )
    name_entry.pack(pady=15)

    continue_button = tk.Button(
        window,
        text="Continue",
        font=("Arial", 14),
        width=20,
        command=lambda: validate_name(name_entry)
    )
    continue_button.pack(pady=15)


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

    welcome_label = tk.Label(
        window,
        text=f"Welcome, {player_name}!",
        font=("Arial", 24, "bold")
    )
    welcome_label.pack(pady=30)

    difficulty_label = tk.Label(
        window,
        text="Choose Difficulty",
        font=("Arial", 20)
    )
    difficulty_label.pack(pady=20)

    # Easy
    easy_button = tk.Button(
        window,
        text="Easy",
        font=("Arial", 14),
        width=20,
        command=lambda: start_difficulty("Easy", 3, 4)
    )
    easy_button.pack(pady=10)

    # Medium
    medium_button = tk.Button(
        window,
        text="Medium",
        font=("Arial", 14),
        width=20,
        command=lambda: start_difficulty("Medium", 4, 4)
    )
    medium_button.pack(pady=10)

    # Hard
    hard_button = tk.Button(
        window,
        text="Hard",
        font=("Arial", 14),
        width=20,
        command=lambda: start_difficulty("Hard", 4, 6)
    )
    hard_button.pack(pady=10)


def start_difficulty(level, rows, cols):

    GameScreen(
        window,
        player_name,
        level,
        rows,
        cols,
        show_main_menu
    )


# Start application
show_main_menu()

window.mainloop()
