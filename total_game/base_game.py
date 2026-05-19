class BaseGame:
    
    project_title = "종합 게임 프로젝트"

    def change_project_title(self, new_title):
        BaseGame.project_title = new_title

    def show_project_title(self):
        print()
        print(f"===== {BaseGame.project_title} =====")

    def get_int_input(self, message):
        while True:
            try:
                number = int(input(message))
                return number
            except ValueError:
                print("숫자로 입력해주세요.")
                continue

    def get_choice_input(self, message, choices):
        while True:
            user_input = input(message)
            user_input = user_input.strip().lower()

            if user_input in choices:
                return user_input

            print(f"잘못 입력했습니다. {choices} 중에서 입력해주세요.")
            continue

    def ask_yes_no(self, message):
        answer = self.get_choice_input(message, ["yes", "no"])
        return answer == "yes"
    