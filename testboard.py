
from game.board import Board


def test_board(rows, cols, difficulty):

    total_cards = rows * cols
    pairs = total_cards // 2

    # Create enough unique values for all pairs
    values = [
        f"Card{i}"
        for i in range(pairs)
    ]

    board = Board(rows, cols, values)

    cards = board.cards
    card_values = [card.value for card in cards]

    print(f"\nTesting {difficulty}")
    print("Total cards:", board.get_total_cards())
    print("Total pairs:", len(set(card_values)))

    assert board.get_total_cards() == total_cards
    assert len(card_values) == total_cards

    for value in values:
        assert card_values.count(value) == 2

    print(f"{difficulty} test passed!")


test_board(3, 4, "Easy")
test_board(4, 4, "Medium")
test_board(4, 6, "Hard")

print("\nAll Board tests passed!")
