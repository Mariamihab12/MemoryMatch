
import tkinter as tk

from game.board import Board
from game.game import Game
from game.result_manager import ResultManager


class GameScreen:

    def __init__(self, window, player_name, level, rows, cols, main_menu_callback):

        self.window = window
        self.player_name = player_name
        self.level = level
        self.rows = rows
        self.cols = cols
        self.main_menu_callback = main_menu_callback

        # Create ResultManager object
        self.result_manager = ResultManager()

        # Available card values
        values = [
            "Apple", "Banana", "Orange",
            "Grape", "Mango", "Cherry",
            "Lemon", "Peach", "Pear",
            "Kiwi", "Melon", "Plum"
        ]

        # Calculate number of pairs
        number_of_pairs = (rows * cols) // 2
        selected_values = values[:number_of_pairs]

        # Create game objects
        self.board = Board(rows, cols, selected_values)
        self.game = Game(self.board)

        # Store button information
        self.buttons = []
        self.selected_indexes = []

        self.is_waiting = False
        self.game_finished = False

        # Timer variable
        self.elapsed_seconds = 0

        # Display game board
        self.show_board()

    def show_board(self):

        # Clear previous screen
        for widget in self.window.winfo_children():
            widget.destroy()

        # Player name
        name_label = tk.Label(
            self.window,
            text=f"Player: {self.player_name}",
            font=("Arial", 16, "bold")
        )
        name_label.pack(pady=10)

        # Score
        self.score_label = tk.Label(
            self.window,
            text="Score: 0",
            font=("Arial", 16)
        )
        self.score_label.pack(pady=10)

        # Timer
        self.timer_label = tk.Label(
            self.window,
            text="Time: 00:00",
            font=("Arial", 16)
        )
        self.timer_label.pack(pady=10)

        # Board frame
        board_frame = tk.Frame(self.window)
        board_frame.pack(pady=20)

        # Create card buttons
        for index in range(self.board.get_total_cards()):

            button = tk.Button(
                board_frame,
                text="?",
                width=10,
                height=4,
                font=("Arial", 14),
                command=lambda i=index: self.select_card(i)
            )

            button.grid(
                row=index // self.cols,
                column=index % self.cols,
                padx=5,
                pady=5
            )

            self.buttons.append(button)

        # Start timer
        self.update_timer()

    def select_card(self, index):

        # Prevent selecting cards while waiting
        if self.is_waiting or self.game_finished:
            return

        # Send selection to Game class
        result = self.game.select_card(index)

        # Ignore invalid selections
        if result in ("invalid", "wait"):
            return

        card = self.board.get_card(index)

        # Reveal selected card
        self.buttons[index].config(text=card.value)

        # Update score
        self.score_label.config(
            text=f"Score: {self.game.get_score()}"
        )

        # First selected card
        if result == "first":

            self.selected_indexes.append(index)

        # Matching cards
        elif result == "match":

            self.selected_indexes.append(index)

            for selected_index in self.selected_indexes:

                self.buttons[selected_index].config(
                    state="disabled",
                    bg="light green"
                )

            self.selected_indexes.clear()

            # Check if game is over
            if self.game.is_game_over():

                self.game_finished = True

                self.final_score = self.game.get_score()
                self.final_time = self.format_time()

                # Save player result
                self.result_manager.save_result(
                    self.player_name,
                    self.level,
                    self.final_score,
                    self.final_time
                )

                # Show results screen
                self.show_results_screen()

        # Different cards
        elif result == "mismatch":

            self.selected_indexes.append(index)

            self.is_waiting = True

            # Hide cards after one second
            self.window.after(1000, self.hide_cards)

    def hide_cards(self):

        # Hide unmatched cards in Game class
        self.game.hide_unmatched_cards()

        # Update buttons
        for index in self.selected_indexes:

            self.buttons[index].config(text="?")

        self.selected_indexes.clear()

        self.is_waiting = False

    def update_timer(self):

        # Stop timer when game is finished
        if self.game_finished:
            return

        minutes = self.elapsed_seconds // 60
        seconds = self.elapsed_seconds % 60

        self.timer_label.config(
            text=f"Time: {minutes:02d}:{seconds:02d}"
        )

        self.elapsed_seconds += 1

        # Update every second
        self.window.after(1000, self.update_timer)

    def format_time(self):

        minutes = self.elapsed_seconds // 60
        seconds = self.elapsed_seconds % 60

        return f"{minutes:02d}:{seconds:02d}"

    def show_results_screen(self):

        # Clear previous screen
        for widget in self.window.winfo_children():
            widget.destroy()

        # Congratulations
        title_label = tk.Label(
            self.window,
            text="Congratulations!",
            font=("Arial", 28, "bold"),
            fg="green"
        )
        title_label.pack(pady=30)

        # Player name
        player_label = tk.Label(
            self.window,
            text=f"Player: {self.player_name}",
            font=("Arial", 18)
        )
        player_label.pack(pady=10)

        # Difficulty
        difficulty_label = tk.Label(
            self.window,
            text=f"Difficulty: {self.level}",
            font=("Arial", 18)
        )
        difficulty_label.pack(pady=10)

        # Final score
        score_label = tk.Label(
            self.window,
            text=f"Final Score: {self.final_score}",
            font=("Arial", 18)
        )
        score_label.pack(pady=10)

        # Time taken
        time_label = tk.Label(
            self.window,
            text=f"Time Taken: {self.final_time}",
            font=("Arial", 18)
        )
        time_label.pack(pady=10)

        # Play Again button
        play_again_button = tk.Button(
            self.window,
            text="Play Again",
            font=("Arial", 14),
            width=20,
            command=self.play_again
        )
        play_again_button.pack(pady=10)

        # Main Menu button
        main_menu_button = tk.Button(
            self.window,
            text="Main Menu",
            font=("Arial", 14),
            width=20,
            command=self.main_menu_callback
        )
        main_menu_button.pack(pady=10)

        # Exit button
        exit_button = tk.Button(
            self.window,
            text="Exit",
            font=("Arial", 14),
            width=20,
            command=self.window.destroy
        )
        exit_button.pack(pady=10)

    def play_again(self):

        # Start a new game with the same settings
        GameScreen(
            self.window,
            self.player_name,
            self.level,
            self.rows,
            self.cols,
            self.main_menu_callback
        )
