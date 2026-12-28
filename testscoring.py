
from game.scoring import Scoring


scoring = Scoring()

# Test 1: Initial score
assert scoring.get_score() == 0
print("Test 1 passed: Initial score")


# Test 2: First pair
scoring.add_points()

assert scoring.get_score() == 10
print("Test 2 passed: First pair gives 10 points")


# Test 3: Second pair
scoring.add_points()

assert scoring.get_score() == 30
print("Test 3 passed: Second pair gives 20 points")


# Test 4: Third pair
scoring.add_points()

assert scoring.get_score() == 60
print("Test 4 passed: Third pair gives 30 points")


# Test 5: Reset score
scoring.reset_score()

assert scoring.get_score() == 0
print("Test 5 passed: Reset score")


# Test 6: Reset matched pairs
scoring.add_points()

assert scoring.get_score() == 10
print("Test 6 passed: Scoring works after reset")


print("All Scoring tests passed!")

