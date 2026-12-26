
from game.scoring import Scoring


# Create scoring object
scoring = Scoring()

# Test 1: Initial score
assert scoring.get_score() == 0
print("Test 1 passed: Initial score")

# Test 2: Add points once
scoring.add_points()

assert scoring.get_score() == 10
print("Test 2 passed: Add points once")

# Test 3: Add points multiple times
scoring.add_points()
scoring.add_points()

assert scoring.get_score() == 30
print("Test 3 passed: Add points multiple times")

# Test 4: Reset score
scoring.reset_score()

assert scoring.get_score() == 0
print("Test 4 passed: Reset score")

# Test 5: Custom points
scoring2 = Scoring(20)
scoring2.add_points()

assert scoring2.get_score() == 20
print("Test 5 passed: Custom points")

print("\nAll scoring tests passed successfully!")
