
import json

from game.result_manager import ResultManager


# Create a clean test file
with open("data/leaderboard_test.json", "w") as file:
    json.dump([], file)


# Create ResultManager object
manager = ResultManager("data/leaderboard_test.json")


# Add test results
manager.save_result("Mariam", "Hard", 120, "01:28")
manager.save_result("Ahmed", "Easy", 50, "02:10")
manager.save_result("Sara", "Medium", 80, "01:45")


# Get leaderboard
leaderboard = manager.get_leaderboard()


# Test 1: Check number of results
assert len(leaderboard) == 3

print("Test 1 passed: All results loaded")


# Test 2: Check sorting order
scores = [result["score"] for result in leaderboard]

assert scores == [120, 80, 50]

print("Test 2 passed: Results sorted correctly")


# Test 3: Check first player
assert leaderboard[0]["player_name"] == "Mariam"

print("Test 3 passed: Highest score player is first")


print("All Leaderboard tests passed!")
