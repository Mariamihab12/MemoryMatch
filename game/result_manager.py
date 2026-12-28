
import json
import os
import shutil


class ResultManager:

    def __init__(self, file_path="data/results.json"):
        self.file_path = file_path
        self.file_is_corrupted = False

    def load_results(self):

        self.file_is_corrupted = False

        if not os.path.exists(self.file_path):
            return []

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                results = json.load(file)

            if not isinstance(results, list):
                self.file_is_corrupted = True
                print("Warning: Results file must contain a JSON list.")
                return []

            return [
                result for result in results
                if isinstance(result, dict)
            ]

        except json.JSONDecodeError:
            self.file_is_corrupted = True
            print("Warning: Results file contains invalid JSON.")
            return []

        except OSError as error:
            print(f"Error reading results file: {error}")
            return []

    def save_result(self, player_name, difficulty, score, time, attempts):

        results = self.load_results()

        # Preserve corrupted file before replacing it
        if self.file_is_corrupted:

            backup_path = self.file_path + ".corrupted"

            counter = 1

            while os.path.exists(backup_path):
                backup_path = (
                    self.file_path + f".corrupted{counter}"
                )
                counter += 1

            try:
                shutil.copy2(self.file_path, backup_path)
                print(f"Corrupted file backed up to: {backup_path}")

            except OSError as error:
                print(f"Could not back up corrupted file: {error}")
                return

        new_result = {
            "player_name": player_name,
            "difficulty": difficulty,
            "score": score,
            "time": time,
            "attempts": attempts
        }

        results.append(new_result)

        try:
            directory = os.path.dirname(self.file_path)

            if directory:
                os.makedirs(directory, exist_ok=True)

            with open(self.file_path, "w", encoding="utf-8") as file:
                json.dump(results, file, indent=4)

        except OSError as error:
            print(f"Error saving results: {error}")

    def convert_time_to_seconds(self, time):

        minutes, seconds = map(int, time.split(":"))

        return minutes * 60 + seconds

    def get_leaderboard(self, difficulty=None):

        results = self.load_results()

        if difficulty is not None:
            results = [
                result for result in results
                if result.get("difficulty") == difficulty
            ]

        leaderboard = sorted(
            results,
            key=lambda result: (
                result.get("difficulty", ""),
                -result.get("score", 0),
                self.convert_time_to_seconds(
                    result.get("time", "00:00")
                ),
                result.get("attempts", float("inf"))
            )
        )

        return leaderboard
