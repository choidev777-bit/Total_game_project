from total_game.account import Account
from total_game.base_game import BaseGame
from total_game.config import ACCOUNT_ID, ACCOUNT_PW, MAX_FAIL, ENGLISH_WORDS, KOREAN_WORDS
from total_game.hangman_game import HangmanGame
from total_game.login_manager import LoginManager
from total_game.mukjjippa_game import MukjjippaGame
from total_game.ranking_board import HangmanRankingBoard, MukjjippaRecordBoard, UpdownRankingBoard
from total_game.updown_game import UpdownGame
from total_game.word_store import WordStore


class GameApp(BaseGame):
    def __init__(self):
        self.account_object = Account(ACCOUNT_ID, ACCOUNT_PW)
        self.login_manager = LoginManager(self.account_object, MAX_FAIL)

        self.updown_ranking_board = UpdownRankingBoard()
        self.hangman_ranking_board = HangmanRankingBoard()
        self.mukjjippa_record_board = MukjjippaRecordBoard()

        self.word_store_object = WordStore(ENGLISH_WORDS, KOREAN_WORDS)

        self.updown_game = UpdownGame(self.updown_ranking_board)
        self.hangman_game = HangmanGame(self.hangman_ranking_board, self.word_store_object)
        self.mukjjippa_game = MukjjippaGame(self.mukjjippa_record_board)

    def menu(self):
        print()
        print("1. 업다운 게임")
        print("2. 행맨 게임")
        print("3. 묵찌빠 게임")
        print("4. 프로그램 종료")
        start = self.get_int_input("게임을 선택하세요: ")
        return start

    def run(self):
        login = self.login_manager.manage_login()

        if login == False:
            return

        game = True

        while game:
            self.show_project_title()
            start = self.menu()

            if start == 1:
                self.updown_game.run_menu()
            elif start == 2:
                self.hangman_game.run_menu()
            elif start == 3:
                self.mukjjippa_game.run_menu()
            elif start == 4:
                game = False
                print("프로그램을 종료합니다.")
            else:
                print("잘못 입력했습니다.")
