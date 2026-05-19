class LoginManager:
    def __init__(self, account_object, max_fail):
        self.account_object = account_object
        self.max_fail = max_fail

    def manage_login(self):
        for i in range(1, self.max_fail + 1):
            user_id = input("ID를 입력하세요: ")
            password = input("PASSWORD를 입력하세요: ")

            if self.account_object.check_login(user_id, password):
                print("로그인 되었습니다.")
                return True

            print(f"ID 또는 PASSWORD가 일치하지 않습니다. 남은 기회: {self.max_fail - i}")

        print("3회 틀려 프로그램을 종료합니다.")
        return False
