class SessionStore:
    def __init__(self):
        self.history = []

    def add(self, entry):
        self.history.append(entry)
