
from game.board import Board

values = ["Apple", "Banana", "Orange"]

board = Board(2, 3, values)

print("Total cards:", board.get_total_cards())

for card in board.cards:
    print(card.value)
