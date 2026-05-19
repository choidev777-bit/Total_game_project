import random

from total_game.base_game import BaseGame
from total_game.config import RSP_CHOICES


class MukjjippaGame(BaseGame):
    game_name = "묵찌빠 게임"
    choices = RSP_CHOICES

    def __init__(self, record_board_object):
        self.record_board_object = record_board_object

    def menu(self):
        print()
        print("1: 게임 시작")
        print("2: 전적 보기")
        print("3: 게임 종료")
        start = self.get_int_input("메뉴를 선택하세요 : ")
        return start

    def run_menu(self):
        game = True

        while game:
            self.show_project_title()
            print(f"[{self.game_name}]")
            start = self.menu()

            if start == 1:
                self.play()
            elif start == 2:
                self.record_board_object.show_record()
            elif start == 3:
                game = False
                print("묵찌빠 게임을 종료하고 전체 메뉴로 돌아갑니다.")
            else:
                print("잘못 입력했습니다.")

    def get_computer_choice(self):
        computer = random.choice(self.choices)
        return computer

    def check_winner(self, user, computer):
        if user == computer:
            return "비김"

        if user == "가위" and computer == "보":
            return "사용자"
        elif user == "바위" and computer == "가위":
            return "사용자"
        elif user == "보" and computer == "바위":
            return "사용자"
        else:
            return "컴퓨터"

    def decide_attacker(self):
        print()
        print("[가위바위보 시작]")

        while True:
            user = self.get_choice_input("가위/바위/보 중 하나를 입력하세요: ", self.choices)
            computer = self.get_computer_choice()
            print("컴퓨터:", computer)

            winner = self.check_winner(user, computer)

            if winner == "비김":
                print("비겼습니다. 다시 가위바위보를 합니다.")
                continue
            elif winner == "사용자":
                print("사용자가 공격권을 가져갑니다.")
                return "사용자"
            else:
                print("컴퓨터가 공격권을 가져갑니다.")
                return "컴퓨터"

    def play_one_game(self):
        attacker = self.decide_attacker()

        print()
        print("[묵찌빠 시작]")

        while True:
            print("현재 공격자:", attacker)
            user = self.get_choice_input("가위/바위/보 중 하나를 입력하세요: ", self.choices)
            computer = self.get_computer_choice()
            print("컴퓨터:", computer)

            if user == computer:
                if attacker == "사용자":
                    print("사용자 승리!")
                    self.record_board_object.register_result("승리")
                else:
                    print("사용자 패배!")
                    self.record_board_object.register_result("패배")
                break

            winner = self.check_winner(user, computer)

            if winner == "사용자":
                attacker = "사용자"
                print("사용자가 공격권을 가져갑니다.")
            else:
                attacker = "컴퓨터"
                print("컴퓨터가 공격권을 가져갑니다.")

    def play(self):
        self.play_one_game()

        replay = self.ask_yes_no("게임을 다시 하시겠습니까? yes / no: ")

        if replay == True:
            self.play()
        else:
            print("메뉴로 돌아갑니다.")
