
from game.result_manager import ResultManager


# Create ResultManager object
manager = ResultManager("data/test_results.json")

# Start with an empty test file
with open("data/test_results.json", "w") as file:
    file.write("[]")


# Test 1: Load empty results
results = manager.load_results()

assert results == []

print("Test 1 passed: Empty results")


# Test 2: Save first result
manager.save_result(
    "Mariam",
    "Hard",
    120,
    "01:28",
    5
)

results = manager.load_results()

assert len(results) == 1
assert results[0]["player_name"] == "Mariam"
assert results[0]["score"] == 120
assert results[0]["attempts"] == 5

print("Test 2 passed: Save first result with attempts")


# Test 3: Save second result
manager.save_result(
    "Ahmed",
    "Easy",
    50,
    "02:10",
    4
)

results = manager.load_results()

assert len(results) == 2
assert results[1]["player_name"] == "Ahmed"
assert results[1]["attempts"] == 4

print("Test 3 passed: Save multiple results")


print("All ResultManager tests passed!")
