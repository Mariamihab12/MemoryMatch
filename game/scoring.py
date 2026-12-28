
class Scoring:

    def __init__(self):
        self.score = 0

    def calculate_score(self, difficulty, attempts, pairs, elapsed_time):

        difficulty_multipliers = {
            "Easy": 1,
            "Medium": 1.5,
            "Hard": 2
        }

        multiplier = difficulty_multipliers[difficulty]

        # Calculate base score
        base = pairs * multiplier * 100

        # Calculate penalties
        extra_attempts = max(0, attempts - pairs)

        attempts_penalty = extra_attempts * 10
        time_penalty = elapsed_time * 2

        # Calculate final score
        penalties = attempts_penalty + time_penalty

        self.score = max(0, int(base - penalties))

        return self.score

    def get_score(self):
        return self.score

    def reset_score(self):
        self.score = 0
