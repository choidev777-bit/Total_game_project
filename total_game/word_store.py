class WordStore:
    def __init__(self, english_words, korean_words):
        self.english_words = english_words
        self.korean_words = korean_words

    def select_word_list(self):
        while True:
            try:
                print()
                print("단어 버전을 선택하세요.")
                print("1: 영어 단어")
                print("2: 한글 단어")
                choice = int(input("선택: "))

                if choice == 1:
                    return self.english_words
                elif choice == 2:
                    return self.korean_words
                else:
                    print("잘못 입력했습니다. 다시 선택해주세요.")
                    continue

            except ValueError:
                print("숫자로 입력해주세요.")
                continue

    def add_word(self):
        while True:
            try:
                print()
                print("어느 목록에 단어를 추가할까요?")
                print("1: 영어 단어")
                print("2: 한글 단어")
                choice = int(input("선택: "))
                break
            except ValueError:
                print("숫자로 입력해주세요.")
                continue

        new_word = input("추가할 단어를 입력하세요: ")
        new_word = new_word.strip().lower()

        if new_word == "":
            print("빈 단어는 추가할 수 없습니다.")
            return

        if new_word.isalpha() == False:
            print("문자로만 입력해주세요.")
            return

        if choice == 1:
            if new_word in self.english_words:
                print("이미 있는 단어입니다.")
            else:
                self.english_words.append(new_word)
                print("영어 단어 목록에 추가되었습니다.")

        elif choice == 2:
            if new_word in self.korean_words:
                print("이미 있는 단어입니다.")
            else:
                self.korean_words.append(new_word)
                print("한글 단어 목록에 추가되었습니다.")

        else:
            print("잘못 입력했습니다.")
