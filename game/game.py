
class Game:

    def __init__(self, board):
        self.board = board
        self.moves = 0
        self.matched_pairs = 0
        self.first_card = None
        self.second_card = None

    def select_card(self, index):

        # Get the selected card
        card = self.board.get_card(index)

        # Prevent selecting an already matched or revealed card
        if card.is_matched or card.is_revealed:
            return "invalid"

        # Prevent selecting another card before resolving the previous pair
        if self.second_card is not None:
            return "wait"

        # Reveal the selected card
        card.reveal()

        # Store the first selected card
        if self.first_card is None:
            self.first_card = card
            return "first"

        # Store the second selected card
        self.second_card = card

        # Count one attempt
        self.moves += 1

        # Compare the two cards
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
