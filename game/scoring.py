
class Scoring:

    def __init__(self, points_per_pair=10):
        self.points_per_pair = points_per_pair
        self.score = 0

    def add_points(self):
        self.score += self.points_per_pair

    def get_score(self):
        return self.score

    def reset_score(self):
        self.score = 0
