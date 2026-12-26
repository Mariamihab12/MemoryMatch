
import random
from game.card import Card


class Board:

    def __init__(self, rows, cols, values):
        self.rows = rows
        self.cols = cols
        self.cards = []

        if rows * cols != len(values) * 2:
            raise ValueError("The number of cards must equal rows * columns")

        self.create_cards(values)
        self.shuffle_cards()

    def create_cards(self, values):
        for value in values:
            card1 = Card(value)
            card2 = Card(value)

            self.cards.append(card1)
            self.cards.append(card2)

    def shuffle_cards(self):
        random.shuffle(self.cards)

    def get_card(self, index):
        return self.cards[index]

    def get_total_cards(self):
        return len(self.cards)
