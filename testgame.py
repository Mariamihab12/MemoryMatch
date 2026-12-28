
from game.board import Board
from game.game import Game


values = ["Apple", "Banana"]

board = Board(2, 2, values)
game = Game(board)

apple_indexes = [
    i for i, card in enumerate(board.cards)
    if card.value == "Apple"
]

banana_indexes = [
    i for i, card in enumerate(board.cards)
    if card.value == "Banana"
]


# Test 1: Initial score
assert game.get_score() == 0
print("Test 1 passed: Initial score")


# Test 2: First card selection
result = game.select_card(apple_indexes[0])

assert result == "first"
print("Test 2 passed: First card selection")


# Test 3: Mismatch
result = game.select_card(banana_indexes[0])

assert result == "mismatch"
assert game.get_moves() == 1
assert game.get_score() == 0

print("Test 3 passed: Mismatch gives no points")


# Test 4: Hide unmatched cards
game.hide_unmatched_cards()

assert not board.get_card(apple_indexes[0]).is_revealed
assert not board.get_card(banana_indexes[0]).is_revealed

print("Test 4 passed: Hide unmatched cards")


# Test 5: Match Apple
game.select_card(apple_indexes[0])
result = game.select_card(apple_indexes[1])

assert result == "match"
assert game.get_matched_pairs() == 1
assert game.get_score() == 10

print("Test 5 passed: Matching cards adds 10 points")


# Test 6: Match Banana
game.select_card(banana_indexes[0])
result = game.select_card(banana_indexes[1])

assert result == "match"
assert game.get_matched_pairs() == 2
assert game.get_score() == 30

print("Test 6 passed: Second match adds 10 points")


# Test 7: Game over
assert game.is_game_over()

print("Test 7 passed: Game over")


# Test 8: Moves counter
assert game.get_moves() == 3

print("Test 8 passed: Moves counter")


print("\nAll integration tests passed!")

