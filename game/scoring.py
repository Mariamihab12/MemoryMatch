
class Scoring:

    def __init__(self):
        self.score = 0
        self.matched_pairs = 0

    def add_points(self):

        self.matched_pairs += 1

        points = self.matched_pairs * 10

        self.score += points

    def get_score(self):

        return self.score

    def reset_score(self):

        self.score = 0
        self.matched_pairs = 0
