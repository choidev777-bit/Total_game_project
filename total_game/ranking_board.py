class UpdownRankingBoard:
    def __init__(self):
        self.ranker = []

    def register_ranker(self, count):
        nickname = input("닉네임을 입력하세요 : ")
        self.ranker.append([count, nickname])
        self.ranker.sort()

    def show_ranking(self):
        if len(self.ranker) == 0:
            print("기록이 없습니다.")
        else:
            print("----명예의 전당----")
            finish = min(3, len(self.ranker))

            for i in range(finish):
                print(f"{i + 1}위 {self.ranker[i][1]} {self.ranker[i][0]}회")


class HangmanRankingBoard:
    def __init__(self):
        self.ranker = []

    def register_ranker(self, result, count, answer):
        nickname = input("닉네임을 입력하세요 : ")

        log = {
            "nickname": nickname,
            "result": result,
            "count": count,
            "answer": answer
        }

        self.ranker.append(log)
        return nickname

    def show_ranking(self):
        if len(self.ranker) == 0:
            print("기록이 없습니다.")
        else:
            print("----플레이 기록----")

            for i in range(0, len(self.ranker)):
                nickname = self.ranker[i]["nickname"]
                result = self.ranker[i]["result"]
                count = self.ranker[i]["count"]
                answer = self.ranker[i]["answer"]
                print(f"{nickname} {result} 시도횟수: {count}회 정답: {answer}")


class MukjjippaRecordBoard:
    def __init__(self):
        self.nickname = ""
        self.win_count = 0
        self.lose_count = 0
        self.total_count = 0
        self.game_logs = []

    def set_nickname(self):
        if self.nickname == "":
            nickname = input("닉네임을 입력하세요 : ")
            nickname = nickname.strip()

            if nickname == "":
                nickname = "이름없음"

            self.nickname = nickname

    def register_result(self, result):
        self.set_nickname()

        self.total_count += 1

        if result == "승리":
            self.win_count += 1
        else:
            self.lose_count += 1

        log = {
            "nickname": self.nickname,
            "result": result,
            "total_count": self.total_count,
            "win_count": self.win_count,
            "lose_count": self.lose_count
        }

        self.game_logs.append(log)

    def show_record(self):
        self.set_nickname()
        print("----전적----")
        print(f"닉네임: {self.nickname}")
        print(f"총 게임 수: {self.total_count}")
        print(f"승리: {self.win_count}")
        print(f"패배: {self.lose_count}")

        if len(self.game_logs) == 0:
            print("전체 게임 기록이 없습니다.")
        else:
            print("----전체 게임 기록----")
            for i in range(0, len(self.game_logs)):
                print(f"{i + 1}번째 게임: {self.game_logs[i]['result']}")
