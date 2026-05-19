import random

from total_game.base_game import BaseGame
from total_game.config import UPDOWN_MIN, UPDOWN_MAX


class UpdownGame(BaseGame):
    game_name = "업다운 게임"

    def __init__(self, ranking_board_object):
        self.ranking_board_object = ranking_board_object

    def menu(self):
        print()
        print("1: 게임 시작")
        print("2: 랭킹 보기")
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
                self.ranking_board_object.show_ranking()
            elif start == 3:
                game = False
                print("업다운 게임을 종료하고 전체 메뉴로 돌아갑니다.")
            else:
                print("잘못 입력했습니다.")

    def play(self):
        print("게임을 시작합니다.")
        count = 0
        target = random.randint(UPDOWN_MIN, UPDOWN_MAX)
        play = True

        while play:
            x = self.get_int_input(f"정답을 입력하세요({UPDOWN_MIN}~{UPDOWN_MAX}) : ")
            count += 1

            if x == target:
                print(f"정답입니다! 시도횟수: {count}회")
                self.ranking_board_object.register_ranker(count)

                replay = self.ask_yes_no("게임을 재시작하시겠습니까? yes / no: ")

                if replay == True:
                    print("새로운 게임을 시작합니다.")
                    target = random.randint(UPDOWN_MIN, UPDOWN_MAX)
                    count = 0
                else:
                    print("메뉴로 돌아갑니다.")
                    play = False

            elif x > target:
                print("낮게 입력하세요.")
            else:
                print("높게 입력하세요.")
