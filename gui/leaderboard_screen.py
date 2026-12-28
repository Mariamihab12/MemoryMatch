
import tkinter as tk
from tkinter import ttk

from game.result_manager import ResultManager


class LeaderboardScreen:

    def __init__(self, window, main_menu_callback):

        self.window = window
        self.main_menu_callback = main_menu_callback

        self.result_manager = ResultManager()

        self.difficulty_filter = tk.StringVar(value="All")

        self.show_leaderboard()

    def show_leaderboard(self):

        # Clear previous screen
        for widget in self.window.winfo_children():
            widget.destroy()

        # Screen title
        title_label = tk.Label(
            self.window,
            text="Leaderboard",
            font=("Arial", 28, "bold"),
            fg="gold"
        )
        title_label.pack(pady=20)

        # Difficulty filter
        filter_frame = tk.Frame(self.window)
        filter_frame.pack(pady=10)

        filter_label = tk.Label(
            filter_frame,
            text="Filter by Difficulty:",
            font=("Arial", 12, "bold")
        )
        filter_label.pack(side="left", padx=5)

        difficulty_menu = ttk.Combobox(
            filter_frame,
            textvariable=self.difficulty_filter,
            values=["All", "Easy", "Medium", "Hard"],
            state="readonly",
            width=12
        )
        difficulty_menu.pack(side="left", padx=5)

        difficulty_menu.bind(
            "<<ComboboxSelected>>",
            lambda event: self.display_results()
        )

        # Table frame
        self.table_frame = tk.Frame(self.window)
        self.table_frame.pack(pady=15)

        # Main Menu button
        main_menu_button = tk.Button(
            self.window,
            text="Main Menu",
            font=("Arial", 14),
            width=20,
            command=self.main_menu_callback
        )
        main_menu_button.pack(pady=20)

        self.display_results()

    def display_results(self):

        # Clear old table
        for widget in self.table_frame.winfo_children():
            widget.destroy()

        selected_difficulty = self.difficulty_filter.get()

        if selected_difficulty == "All":
            leaderboard = self.result_manager.get_leaderboard()
        else:
            leaderboard = self.result_manager.get_leaderboard(
                selected_difficulty
            )

        # Table headers
        headers = [
            "Rank",
            "Player",
            "Difficulty",
            "Score",
            "Time",
            "Attempts"
        ]

        for column, header in enumerate(headers):

            label = tk.Label(
                self.table_frame,
                text=header,
                font=("Arial", 12, "bold"),
                width=13,
                relief="solid",
                padx=5,
                pady=8
            )

            label.grid(row=0, column=column)

        # Empty leaderboard message
        if not leaderboard:

            empty_label = tk.Label(
                self.table_frame,
                text="No results available yet!",
                font=("Arial", 14)
            )
            empty_label.grid(
                row=1,
                column=0,
                columnspan=len(headers),
                pady=15
            )
            return

        # Display results
        previous_difficulty = None
        rank = 0

        for index, result in enumerate(leaderboard):

            current_difficulty = result["difficulty"]

            # Reset rank when difficulty changes
            if current_difficulty != previous_difficulty:
                rank = 1
                previous_difficulty = current_difficulty
            else:
                rank += 1

            row_data = [
                rank,
                result["player_name"],
                current_difficulty,
                result["score"],
                result.get("time", "N/A"),
                result.get("attempts", "N/A")
            ]

            for column, value in enumerate(row_data):

                label = tk.Label(
                    self.table_frame,
                    text=str(value),
                    font=("Arial", 11),
                    width=13,
                    relief="solid",
                    padx=5,
                    pady=8
                )

                label.grid(
                    row=index + 1,
                    column=column
                )
