
import tkinter as tk

from game.result_manager import ResultManager


class LeaderboardScreen:

    def __init__(self, window, main_menu_callback):

        self.window = window
        self.main_menu_callback = main_menu_callback

        self.result_manager = ResultManager()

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
        title_label.pack(pady=25)

        # Table frame
        table_frame = tk.Frame(self.window)
        table_frame.pack(pady=20)

        # Table headers
        headers = ["Rank", "Player", "Difficulty", "Score"]

        for column, header in enumerate(headers):

            label = tk.Label(
                table_frame,
                text=header,
                font=("Arial", 14, "bold"),
                width=15,
                relief="solid",
                padx=5,
                pady=8
            )

            label.grid(row=0, column=column)

        # Get sorted results
        leaderboard = self.result_manager.get_leaderboard()

        # Display results
        for index, result in enumerate(leaderboard):

            row_data = [
                index + 1,
                result["player_name"],
                result["difficulty"],
                result["score"]
            ]

            for column, value in enumerate(row_data):

                label = tk.Label(
                    table_frame,
                    text=str(value),
                    font=("Arial", 12),
                    width=15,
                    relief="solid",
                    padx=5,
                    pady=8
                )

                label.grid(
                    row=index + 1,
                    column=column
                )

        # Empty leaderboard message
        if len(leaderboard) == 0:

            empty_label = tk.Label(
                self.window,
                text="No results available yet!",
                font=("Arial", 14)
            )
            empty_label.pack(pady=15)

        # Main Menu button
        main_menu_button = tk.Button(
            self.window,
            text="Main Menu",
            font=("Arial", 14),
            width=20,
            command=self.main_menu_callback
        )
        main_menu_button.pack(pady=25)
