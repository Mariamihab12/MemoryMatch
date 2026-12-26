class Card:

    def __init__(self, value):
        self.value = value
        self.is_revealed = False
        self.is_matched = False


    def reveal(self):
        if not self.is_matched:
            self.is_revealed = True

    def hide(self):
        if not self.is_matched:
            self.is_revealed = False

    def mark_matched(self):
        self.is_matched = True
        self.is_revealed = True