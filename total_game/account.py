class Account:
    def __init__(self, user_id, password):
        self.id = user_id
        self.pw = password

    def check_login(self, user_id, password):
        return user_id == self.id and password == self.pw
