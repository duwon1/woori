from groq import Groq
import os
import re
import shutil
import time
from dotenv import load_dotenv
from termcolor import colored
import pyfiglet

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-20b"
SYSTEM_PROMPT = (
    "너는 친절한 도우미야. 한국어로 대답해. "
    "터미널에 출력되니까 <br> 같은 HTML 태그는 절대 쓰지 말고, 줄바꿈은 그냥 줄을 바꿔서 써."
)
MAX_TURNS = 10  # 기억할 대화 횟수 (너무 길어지면 토큰이 많이 들어서 오래된 것부터 버림)

# 색 설정: 여기만 바꾸면 전체 색이 바뀜
USER_COLOR = "light_blue"   # 내 질문
BOT_COLOR = "light_green"   # 챗봇 답변
INFO_COLOR = "dark_grey"    # 안내, 구분선, 시간
ERROR_COLOR = "light_red"   # 오류


BR_TAG = re.compile(r"<\s*/?\s*br\s*/?\s*>", re.IGNORECASE)  # <br>, <br/>, <br />


class BrCleaner:
    """스트리밍 조각에서 <br> 태그를 줄바꿈으로 바꾼다.

    '<', 'br', '>' 가 서로 다른 조각으로 올 수 있어서, '<' 이후는 '>' 가 올 때까지 잠시 보관한다.
    """

    def __init__(self) -> None:
        self.buffer = ""

    def feed(self, piece: str) -> str:
        self.buffer += piece
        out = ""
        while self.buffer:
            start = self.buffer.find("<")
            if start == -1:           # 태그가 없으면 전부 출력
                out += self.buffer
                self.buffer = ""
                break
            out += self.buffer[:start]
            self.buffer = self.buffer[start:]
            end = self.buffer.find(">")
            if end == -1:
                if len(self.buffer) <= 8:   # 태그일 수도 있으니 다음 조각을 기다림
                    break
                out += "<"                  # 태그가 아님 ('3 < 5' 같은 경우)
                self.buffer = self.buffer[1:]
                continue
            tag = self.buffer[:end + 1]
            out += "\n" if BR_TAG.fullmatch(tag) else tag
            self.buffer = self.buffer[end + 1:]
        return out

    def flush(self) -> str:
        rest, self.buffer = self.buffer, ""
        return rest


def line() -> str:
    """터미널 너비에 맞는 구분선."""
    return colored("─" * min(shutil.get_terminal_size().columns, 60), INFO_COLOR)


def new_messages() -> list:
    """system 메시지만 있는 새 대화 기록을 만든다."""
    return [{"role": "system", "content": SYSTEM_PROMPT}]


def trim(messages: list) -> list:
    """system 메시지 + 최근 MAX_TURNS번의 대화만 남긴다."""
    return messages[:1] + messages[1:][-MAX_TURNS * 2:]


def ask(messages: list) -> str:
    """질문을 보내고 답변을 한 조각씩 화면에 출력한 뒤, 전체 답변을 돌려준다."""
    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True,  # 답변이 완성되기 전에 조각 단위로 받음
    )

    start = time.perf_counter()
    answer = ""
    cleaner = BrCleaner()
    print(colored("챗봇 ▶ ", BOT_COLOR, attrs=["bold"]), end="")
    for chunk in stream:
        piece = cleaner.feed(chunk.choices[0].delta.content or "")
        answer += piece
        print(colored(piece, BOT_COLOR), end="", flush=True)

    rest = cleaner.flush()  # 남은 글자
    answer += rest
    print(colored(rest, BOT_COLOR), end="", flush=True)

    elapsed = time.perf_counter() - start
    print(colored(f"\n({elapsed:.1f}초)", INFO_COLOR))
    return answer


def main() -> None:
    print(colored(pyfiglet.figlet_format("Groq Chat"), "cyan"))
    print(line())
    print(f"  {colored('exit', 'yellow')}    대화 종료")
    print(f"  {colored('/reset', 'yellow')}  대화 기록 지우기")
    print(line())

    messages = new_messages()

    while True:
        print()
        user_input = input(colored("나 ▶ ", USER_COLOR, attrs=["bold"])).strip()

        if user_input.lower() in ("exit", "quit", "종료"):
            print(colored("대화를 종료합니다.", INFO_COLOR))
            break
        if user_input == "/reset":
            messages = new_messages()
            print(colored("대화 기록을 지웠습니다.", "yellow"))
            continue
        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})
        messages = trim(messages)

        print()
        try:
            answer = ask(messages)
        except Exception as e:  # 네트워크, 키, 사용량 제한 오류 등
            print(colored(f"오류: {e}", ERROR_COLOR, attrs=["bold"]))
            messages.pop()  # 실패한 질문은 기록에서 뺌
            continue

        messages.append({"role": "assistant", "content": answer})
        print(line())


if __name__ == "__main__":
    main()
