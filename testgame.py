
from game.board import Board
from game.game import Game


# Create a board
values = ["Apple", "Banana"]
board = Board(2, 2, values)

# Create a game
game = Game(board)

# Find card indexes after shuffling
apple_indexes = [
    i for i, card in enumerate(board.cards)
    if card.value == "Apple"
]

banana_indexes = [
    i for i, card in enumerate(board.cards)
    if card.value == "Banana"
]


# Test 1: Initial game state
assert game.get_moves() == 0
assert game.get_matched_pairs() == 0
assert game.is_game_over() == False

print("Test 1 passed: Initial game state")


# Test 2: Select first card
result = game.select_card(apple_indexes[0])

assert result == "first"
assert board.get_card(apple_indexes[0]).is_revealed == True

print("Test 2 passed: First card selection")


# Test 3: Select a different card
result = game.select_card(banana_indexes[0])

assert result == "mismatch"
assert game.get_moves() == 1
assert game.get_matched_pairs() == 0

print("Test 3 passed: Mismatched cards")


# Test 4: Prevent selecting another card
result = game.select_card(apple_indexes[1])

assert result == "wait"

print("Test 4 passed: Waiting for unmatched cards")


# Test 5: Hide unmatched cards
game.hide_unmatched_cards()

assert board.get_card(apple_indexes[0]).is_revealed == False
assert board.get_card(banana_indexes[0]).is_revealed == False

print("Test 5 passed: Hide unmatched cards")


# Test 6: Match Apple cards
game.select_card(apple_indexes[0])
result = game.select_card(apple_indexes[1])

assert result == "match"
assert game.get_matched_pairs() == 1

print("Test 6 passed: Matching Apple cards")


# Test 7: Match Banana cards
game.select_card(banana_indexes[0])
result = game.select_card(banana_indexes[1])

assert result == "match"
assert game.get_matched_pairs() == 2

print("Test 7 passed: Matching Banana cards")


# Test 8: Game over
assert game.is_game_over() == True

print("Test 8 passed: Game over")


# Test 9: Moves counter
assert game.get_moves() == 3

print("Test 9 passed: Moves counter")

print("\nAll tests passed successfully!")
