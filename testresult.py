
from game.result_manager import ResultManager


# Create ResultManager object
manager = ResultManager("data/test_results.json")


# Test 1: Load empty results
results = manager.load_results()

assert results == []

print("Test 1 passed: Empty results")


# Test 2: Save first result
manager.save_result(
    "Mariam",
    "Hard",
    120,
    "01:28"
)

results = manager.load_results()

assert len(results) == 1
assert results[0]["player_name"] == "Mariam"
assert results[0]["score"] == 120

print("Test 2 passed: Save first result")


# Test 3: Save second result
manager.save_result(
    "Ahmed",
    "Easy",
    50,
    "02:10"
)

results = manager.load_results()

assert len(results) == 2

print("Test 3 passed: Save multiple results")


print("All ResultManager tests passed!")
