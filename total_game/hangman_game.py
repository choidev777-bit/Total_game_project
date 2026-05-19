import random

from total_game.base_game import BaseGame


class HangmanGame(BaseGame):
    game_name = "행맨 게임"

    def __init__(self, ranking_board_object, word_store_object):
        self.ranking_board_object = ranking_board_object
        self.word_store_object = word_store_object

    def menu(self):
        print()
        print("1: 게임 시작")
        print("2: 기록 보기")
        print("3: 게임 종료")
        print("4: 단어 추가")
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
                print("행맨 게임을 종료하고 전체 메뉴로 돌아갑니다.")
            elif start == 4:
                self.word_store_object.add_word()
            else:
                print("잘못 입력했습니다.")

    def hide_word(self, answer, written):
        hide = []

        for i in range(0, len(answer)):
            check = answer[i] in written

            if check == True:
                hide.append(answer[i])
            else:
                hide.append("_")

        return " ".join(hide)

    def select_life(self):
        print()
        print("난이도를 선택하세요.")
        print("1: 쉬움 / life 8")
        print("2: 보통 / life 6")
        print("3: 어려움 / life 4")

        level = self.get_int_input("난이도 선택: ")

        if level == 1:
            life = 8
        elif level == 2:
            life = 6
        elif level == 3:
            life = 4
        else:
            print("잘못 입력했습니다. 보통 난이도로 시작합니다.")
            life = 6

        return life

    def play(self):
        print("게임을 시작합니다.")

        words = self.word_store_object.select_word_list()
        life = self.select_life()

        count = 0
        written = set()
        play = True
        answer = random.choice(words)

        while play:
            print()
            print("단어:", self.hide_word(answer, written))
            print(f"남은 기회: {life}회")

            if len(written) == 0:
                print("입력한 글자: 없음")
            else:
                print("입력한 글자:", ", ".join(sorted(written)))

            guess = input("글자 또는 전체 단어를 입력하세요: ")
            guess = guess.strip().lower()

            if guess.isalpha() == False:
                print("문자만 입력해주세요.")
                continue

            if len(guess) > 1:
                count += 1

                if guess == answer:
                    print("전체 단어를 맞혔습니다!")
                    print("승리했습니다!")
                    print("정답 단어:", answer)
                    self.ranking_board_object.register_ranker("승리", count, answer)
                    play = False
                else:
                    print("전체 단어가 틀렸습니다.")
                    life -= 1

                    if life <= 0:
                        print("패배했습니다.")
                        print("정답 단어:", answer)
                        self.ranking_board_object.register_ranker("패배", count, answer)
                        play = False

                continue

            if len(guess) != 1:
                print("한 글자만 입력해주세요.")
                continue

            if guess in written:
                print("이미 입력한 글자입니다.")
                continue

            written.add(guess)
            count += 1

            if guess in answer:
                print("정답에 포함된 글자입니다.")
            else:
                print("틀렸습니다.")
                life -= 1

            ghostword = self.hide_word(answer, written)

            if ghostword.find("_") == -1:
                print("승리했습니다!")
                print("정답 단어:", answer)
                self.ranking_board_object.register_ranker("승리", count, answer)
                play = False
            elif life <= 0:
                print("패배했습니다.")
                print("정답 단어:", answer)
                self.ranking_board_object.register_ranker("패배", count, answer)
                play = False

        replay = self.ask_yes_no("게임을 다시 하시겠습니까? yes / no: ")
        if replay == True:
            self.play()
        else:
            print("메뉴로 돌아갑니다.")
