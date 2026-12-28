
from game.scoring import Scoring


class Game:

    def __init__(self, board, difficulty="Easy"):
        self.board = board
        self.scoring = Scoring()

        self.difficulty = difficulty

        self.moves = 0
        self.matched_pairs = 0

        self.first_card = None
        self.second_card = None

    def select_card(self, index):

        card = self.board.get_card(index)

        if card.is_matched or card.is_revealed:
            return "invalid"

        if self.second_card is not None:
            return "wait"

        card.reveal()

        if self.first_card is None:
            self.first_card = card
            return "first"

        self.second_card = card
        self.moves += 1

        if self.first_card.value == self.second_card.value:

            self.first_card.mark_matched()
            self.second_card.mark_matched()

            self.matched_pairs += 1

            self.first_card = None
            self.second_card = None

            return "match"

        else:
            return "mismatch"

    def hide_unmatched_cards(self):

        if self.first_card is not None and self.second_card is not None:

            self.first_card.hide()
            self.second_card.hide()

            self.first_card = None
            self.second_card = None

    def is_game_over(self):
        return self.matched_pairs == self.board.get_total_cards() // 2

    def get_moves(self):
        return self.moves

    def get_matched_pairs(self):
        return self.matched_pairs

    def get_score(self, elapsed_time=0):

        return self.scoring.calculate_score(
            difficulty=self.difficulty,
            attempts=self.moves,
            pairs=self.matched_pairs,
            elapsed_time=elapsed_time
        )
