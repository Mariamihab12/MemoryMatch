
from game.scoring import Scoring


scoring = Scoring()

# Test 1: Initial score
assert scoring.get_score() == 0
print("Test 1 passed: Initial score")


# Test 2: Easy difficulty
score = scoring.calculate_score(
    difficulty="Easy",
    attempts=8,
    pairs=6,
    elapsed_time=60
)

assert score == 460
print("Test 2 passed: Easy difficulty scoring")


# Test 3: Medium difficulty
score = scoring.calculate_score(
    difficulty="Medium",
    attempts=10,
    pairs=8,
    elapsed_time=50
)

assert score == 1080
print("Test 3 passed: Medium difficulty scoring")


# Test 4: Hard difficulty
score = scoring.calculate_score(
    difficulty="Hard",
    attempts=15,
    pairs=12,
    elapsed_time=100
)

assert score == 2170
print("Test 4 passed: Hard difficulty scoring")


# Test 5: Score cannot be negative
score = scoring.calculate_score(
    difficulty="Easy",
    attempts=100,
    pairs=6,
    elapsed_time=1000
)

assert score == 0
print("Test 5 passed: Score cannot be negative")


# Test 6: Reset score
scoring.reset_score()

assert scoring.get_score() == 0
print("Test 6 passed: Reset score")


print("All Scoring tests passed!")
