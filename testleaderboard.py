
import json

from game.result_manager import ResultManager


# Create a clean test file
with open("data/leaderboard_test.json", "w") as file:
    json.dump([], file)


# Create ResultManager object
manager = ResultManager("data/leaderboard_test.json")


# Add test results
manager.save_result("Mariam", "Hard", 120, "01:28", 5)

manager.save_result("Ahmed", "Easy", 50, "02:10", 4)

manager.save_result("Sara", "Medium", 80, "01:45", 6)

manager.save_result("Nour", "Easy", 70, "03:00", 6)

manager.save_result("Ali", "Easy", 50, "01:50", 7)

manager.save_result("Mona", "Easy", 50, "01:50", 3)


# Test 1: Check number of results
leaderboard = manager.get_leaderboard()

assert len(leaderboard) == 6

print("Test 1 passed: All results loaded")


# Test 2: Check sorting by difficulty and score
easy_leaderboard = manager.get_leaderboard("Easy")

players = [
    result["player_name"]
    for result in easy_leaderboard
]

assert players == ["Nour", "Mona", "Ali", "Ahmed"]

print("Test 2 passed: Results sorted by score")


# Test 3: Check time tie-breaker
# Mona and Ali have the same score.
# Mona has fewer attempts, but both have the same time.
# So Mona should come first.

assert easy_leaderboard[1]["player_name"] == "Mona"
assert easy_leaderboard[2]["player_name"] == "Ali"

print("Test 3 passed: Attempts tie-breaker")


# Test 4: Check difficulty filter
hard_leaderboard = manager.get_leaderboard("Hard")

assert len(hard_leaderboard) == 1
assert hard_leaderboard[0]["player_name"] == "Mariam"

print("Test 4 passed: Difficulty filter")


# Test 5: Check all difficulties
all_difficulties = manager.get_leaderboard()

difficulties = set(
    result["difficulty"]
    for result in all_difficulties
)

assert difficulties == {"Easy", "Medium", "Hard"}

print("Test 5 passed: All difficulties available")


print("\nAll Leaderboard tests passed!")
