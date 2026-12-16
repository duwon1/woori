import time

from termcolor import colored

# cheatbot_2 의 색, 구분선, <br> 정리 기능을 그대로 가져와 사용
from v07_03_cheatbot_2 import (
    BOT_COLOR, ERROR_COLOR, INFO_COLOR, MODEL, USER_COLOR,
    BrCleaner, client, line, trim,
)

# 역할(system 메시지)을 바꾸면 같은 질문에도 답이 달라짐
PERSONAS = {
    "1": ("도우미", "너는 친절한 도우미야. 한국어로 대답해."),
    "2": ("요리사", "너는 20년 경력의 요리사야. 모든 질문을 요리에 빗대어 쉽게 설명해."),
    "3": ("코딩 선생님", "너는 초보자를 가르치는 파이썬 선생님이야. 짧은 예제 코드와 함께 쉽게 설명해."),
    "4": ("반말 친구", "너는 편한 친구야. 반말로 짧고 재밌게 대답해."),
    "5": ("영어 번역가", "입력된 한국어를 자연스러운 영어로 번역만 해. 다른 설명은 하지 마."),
}
NO_HTML = " 터미널에 출력되니까 <br> 같은 HTML 태그는 쓰지 말고 줄을 바꿔서 써."

temperature = 0.7  # 0에 가까울수록 일정하게, 1에 가까울수록 다양하게 대답


def choose_persona() -> tuple[str, str]:
    """번호로 역할을 고른다."""
    print(colored("역할을 고르세요", "yellow"))
    for key, (name, _) in PERSONAS.items():
        print(f"  {colored(key, 'yellow')}. {name}")
    while True:
        key = input(colored("번호 ▶ ", USER_COLOR, attrs=["bold"])).strip()
        if key in PERSONAS:
            return PERSONAS[key]
        print(colored("목록에 있는 번호를 입력하세요.", ERROR_COLOR))


def ask(messages: list) -> str:
    """답변을 한 조각씩 출력하고 전체 답변을 돌려준다."""
    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=temperature,
        stream=True,
    )
    start = time.perf_counter()
    answer, cleaner = "", BrCleaner()
    print(colored("챗봇 ▶ ", BOT_COLOR, attrs=["bold"]), end="")
    for chunk in stream:
        piece = cleaner.feed(chunk.choices[0].delta.content or "")
        answer += piece
        print(colored(piece, BOT_COLOR), end="", flush=True)
    rest = cleaner.flush()
    answer += rest
    print(colored(rest, BOT_COLOR), end="", flush=True)
    print(colored(f"\n({time.perf_counter() - start:.1f}초)", INFO_COLOR))
    return answer


def main() -> None:
    global temperature

    name, prompt = choose_persona()
    messages = [{"role": "system", "content": prompt + NO_HTML}]

    print(line())
    print(f"  역할: {colored(name, 'cyan')}   temperature: {colored(temperature, 'cyan')}")
    print(f"  {colored('/persona', 'yellow')}  역할 바꾸기")
    print(f"  {colored('/temp 0.2', 'yellow')}  temperature 바꾸기 (0~1)")
    print(f"  {colored('exit', 'yellow')}      종료")
    print(line())

    while True:
        print()
        user_input = input(colored("나 ▶ ", USER_COLOR, attrs=["bold"])).strip()

        if user_input.lower() in ("exit", "quit", "종료"):
            print(colored("대화를 종료합니다.", INFO_COLOR))
            break
        if user_input == "/persona":
            name, prompt = choose_persona()
            messages = [{"role": "system", "content": prompt + NO_HTML}]  # 대화 기록도 새로 시작
            print(colored(f"역할을 '{name}'(으)로 바꾸고 대화를 새로 시작합니다.", "yellow"))
            continue
        if user_input.startswith("/temp"):
            try:
                value = float(user_input.split()[1])
                if not 0 <= value <= 1:
                    raise ValueError
                temperature = value
                print(colored(f"temperature = {temperature}", "yellow"))
            except (IndexError, ValueError):
                print(colored("사용법: /temp 0.5  (0 이상 1 이하)", ERROR_COLOR))
            continue
        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})
        messages = trim(messages)

        print()
        try:
            answer = ask(messages)
        except Exception as e:
            print(colored(f"오류: {e}", ERROR_COLOR, attrs=["bold"]))
            messages.pop()
            continue

        messages.append({"role": "assistant", "content": answer})
        print(line())


if __name__ == "__main__":
    main()
