
import tkinter as tk
from tkinter import messagebox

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

        self.result_manager = ResultManager()

        self.values = [
            "Apple", "Banana", "Orange",
            "Grape", "Mango", "Cherry",
            "Lemon", "Peach", "Pear",
            "Kiwi", "Melon", "Plum"
        ]

        # Store scheduled callback IDs
        self.timer_after_id = None
        self.hide_after_id = None

        self.initialize_game()
        self.show_board()

    def initialize_game(self):

        number_of_pairs = (self.rows * self.cols) // 2
        selected_values = self.values[:number_of_pairs]

        # Create new game objects
        self.board = Board(self.rows, self.cols, selected_values)
        self.game = Game(self.board, difficulty=self.level)

        self.total_pairs = number_of_pairs

        self.buttons = []
        self.selected_indexes = []

        self.is_waiting = False
        self.game_finished = False

        # Reset timer
        self.elapsed_seconds = 0
        self.timer_started = False

    def cancel_pending_callbacks(self):

        # Cancel timer callback
        if self.timer_after_id is not None:
            try:
                self.window.after_cancel(self.timer_after_id)
            except tk.TclError:
                pass

            self.timer_after_id = None

        # Cancel hide cards callback
        if self.hide_after_id is not None:
            try:
                self.window.after_cancel(self.hide_after_id)
            except tk.TclError:
                pass

            self.hide_after_id = None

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

        # Statistics frame
        stats_frame = tk.Frame(self.window)
        stats_frame.pack(pady=10)

        # Score
        self.score_label = tk.Label(
            stats_frame,
            text="Score: 0",
            font=("Arial", 14, "bold"),
            width=18
        )
        self.score_label.grid(row=0, column=0, padx=5)

        # Attempts
        self.attempts_label = tk.Label(
            stats_frame,
            text="Attempts: 0",
            font=("Arial", 14),
            width=18
        )
        self.attempts_label.grid(row=0, column=1, padx=5)

        # Matched pairs
        self.matched_label = tk.Label(
            stats_frame,
            text="Matched Pairs: 0",
            font=("Arial", 14),
            width=18
        )
        self.matched_label.grid(row=1, column=0, padx=5, pady=10)

        # Remaining pairs
        self.remaining_label = tk.Label(
            stats_frame,
            text=f"Remaining Pairs: {self.total_pairs}",
            font=("Arial", 14),
            width=18
        )
        self.remaining_label.grid(row=1, column=1, padx=5, pady=10)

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

        # Game controls
        controls_frame = tk.Frame(self.window)
        controls_frame.pack(pady=15)

        restart_button = tk.Button(
            controls_frame,
            text="Restart",
            font=("Arial", 12),
            width=15,
            command=self.restart_game
        )
        restart_button.grid(row=0, column=0, padx=10)

        menu_button = tk.Button(
            controls_frame,
            text="Main Menu",
            font=("Arial", 12),
            width=15,
            command=self.go_to_main_menu
        )
        menu_button.grid(row=0, column=1, padx=10)

        exit_button = tk.Button(
            controls_frame,
            text="Exit",
            font=("Arial", 12),
            width=15,
            command=self.window.destroy
        )
        exit_button.grid(row=0, column=2, padx=10)

        self.update_statistics()

    def select_card(self, index):

        if self.is_waiting or self.game_finished:
            return

        result = self.game.select_card(index)

        if result in ("invalid", "wait"):
            return

        card = self.board.get_card(index)

        self.buttons[index].config(text=card.value)

        # Start timer on first valid selection
        if result == "first":
            self.start_timer()

        self.update_statistics()

        if result == "first":

            self.selected_indexes.append(index)

        elif result == "match":

            self.selected_indexes.append(index)

            for selected_index in self.selected_indexes:

                self.buttons[selected_index].config(
                    state="disabled",
                    bg="light green"
                )

            self.selected_indexes.clear()

            self.update_statistics()

            if self.game.is_game_over():

                self.game_finished = True

                self.final_score = self.game.get_score(
                    self.elapsed_seconds
                )

                self.final_time = self.format_time()

                self.result_manager.save_result(
                    self.player_name,
                    self.level,
                    self.final_score,
                    self.final_time,
                    self.game.get_moves()
                )

                self.show_results_screen()

        elif result == "mismatch":

            self.selected_indexes.append(index)

            self.is_waiting = True

            self.hide_after_id = self.window.after(
                1000,
                self.hide_cards
            )

    def update_statistics(self):

        current_score = self.game.get_score(
            self.elapsed_seconds
        )

        self.score_label.config(
            text=f"Score: {current_score}"
        )

        self.attempts_label.config(
            text=f"Attempts: {self.game.get_moves()}"
        )

        matched = self.game.get_matched_pairs()

        self.matched_label.config(
            text=f"Matched Pairs: {matched}"
        )

        remaining = self.total_pairs - matched

        self.remaining_label.config(
            text=f"Remaining Pairs: {remaining}"
        )

    def hide_cards(self):

        self.hide_after_id = None

        if self.game_finished:
            return

        self.game.hide_unmatched_cards()

        for index in self.selected_indexes:

            self.buttons[index].config(text="?")

        self.selected_indexes.clear()

        self.is_waiting = False

        self.update_statistics()

    def start_timer(self):

        if not self.timer_started:

            self.timer_started = True

            self.timer_label.config(text="Time: 00:00")

            self.timer_after_id = self.window.after(
                1000,
                self.update_timer
            )

    def update_timer(self):

        self.timer_after_id = None

        if self.game_finished:
            return

        self.elapsed_seconds += 1

        minutes = self.elapsed_seconds // 60
        seconds = self.elapsed_seconds % 60

        self.timer_label.config(
            text=f"Time: {minutes:02d}:{seconds:02d}"
        )

        self.update_statistics()

        self.timer_after_id = self.window.after(
            1000,
            self.update_timer
        )

    def format_time(self):

        minutes = self.elapsed_seconds // 60
        seconds = self.elapsed_seconds % 60

        return f"{minutes:02d}:{seconds:02d}"

    def restart_game(self):

        answer = messagebox.askyesno(
            "Restart Game",
            "Are you sure you want to restart the game?"
        )

        if not answer:
            return

        # Cancel old scheduled callbacks
        self.cancel_pending_callbacks()

        # Reset game state and create a new board
        self.initialize_game()

        # Display the new game
        self.show_board()

    def go_to_main_menu(self):

        answer = messagebox.askyesno(
            "Main Menu",
            "Are you sure you want to leave the current game?"
        )

        if not answer:
            return

        self.cancel_pending_callbacks()

        self.game_finished = True

        self.main_menu_callback()

    def show_results_screen(self):

        # Stop any remaining scheduled callbacks
        self.cancel_pending_callbacks()

        for widget in self.window.winfo_children():
            widget.destroy()

        title_label = tk.Label(
            self.window,
            text="Congratulations!",
            font=("Arial", 28, "bold"),
            fg="green"
        )
        title_label.pack(pady=30)

        player_label = tk.Label(
            self.window,
            text=f"Player: {self.player_name}",
            font=("Arial", 18)
        )
        player_label.pack(pady=10)

        difficulty_label = tk.Label(
            self.window,
            text=f"Difficulty: {self.level}",
            font=("Arial", 18)
        )
        difficulty_label.pack(pady=10)

        score_label = tk.Label(
            self.window,
            text=f"Final Score: {self.final_score}",
            font=("Arial", 18)
        )
        score_label.pack(pady=10)

        attempts_label = tk.Label(
            self.window,
            text=f"Attempts: {self.game.get_moves()}",
            font=("Arial", 18)
        )
        attempts_label.pack(pady=10)

        time_label = tk.Label(
            self.window,
            text=f"Time Taken: {self.final_time}",
            font=("Arial", 18)
        )
        time_label.pack(pady=10)

        play_again_button = tk.Button(
            self.window,
            text="Play Again",
            font=("Arial", 14),
            width=20,
            command=self.play_again
        )
        play_again_button.pack(pady=10)

        main_menu_button = tk.Button(
            self.window,
            text="Main Menu",
            font=("Arial", 14),
            width=20,
            command=self.main_menu_callback
        )
        main_menu_button.pack(pady=10)

        exit_button = tk.Button(
            self.window,
            text="Exit",
            font=("Arial", 14),
            width=20,
            command=self.window.destroy
        )
        exit_button.pack(pady=10)

    def play_again(self):

        self.cancel_pending_callbacks()

        GameScreen(
            self.window,
            self.player_name,
            self.level,
            self.rows,
            self.cols,
            self.main_menu_callback
        )
