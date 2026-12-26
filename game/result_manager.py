
import json
import os


class ResultManager:

    def __init__(self, file_path="data/results.json"):
        self.file_path = file_path

    def load_results(self):

        if not os.path.exists(self.file_path):
            return []

        with open(self.file_path, "r") as file:
            content = file.read()

        if content.strip() == "":
            return []

        results = json.loads(content)

        return results

    def save_result(self, player_name, difficulty, score, time):

        results = self.load_results()

        new_result = {
            "player_name": player_name,
            "difficulty": difficulty,
            "score": score,
            "time": time
        }

        results.append(new_result)

        with open(self.file_path, "w") as file:
            json.dump(results, file, indent=4)


    def get_leaderboard(self):

        results = self.load_results()

        # Sort results by score from highest to lowest
        leaderboard = sorted(
            results,
            key=lambda result: result["score"],
            reverse=True
        )

        return leaderboard