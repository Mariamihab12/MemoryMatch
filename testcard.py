from game.card import Card

card1 = Card("Apple")

print("Initial state:")
print(card1.value)
print(card1.is_revealed)
print(card1.is_matched)

card1.reveal()

print("\nAfter reveal:")
print(card1.is_revealed)

card1.hide()

print("\nAfter hide:")
print(card1.is_revealed)

card1.reveal()
card1.mark_matched()

print("\nAfter matching:")
print(card1.is_revealed)
print(card1.is_matched)

card1.hide()

print("\nAfter trying to hide matched card:")
print(card1.is_revealed)