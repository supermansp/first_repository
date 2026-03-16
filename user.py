class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email
        self.active = True

    def deactivate(self):
        self.active = False

    def activate(self):
        self.active = True

    def __repr__(self):
        return f"User(username={self.username}, email={self.email}, active={self.active})"