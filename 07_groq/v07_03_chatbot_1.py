from groq import Groq
import os
from dotenv import load_dotenv
from termcolor import colored
import pyfiglet

# 키 환경변수로 불러오기
load_dotenv()

# groq 클라이언트 생성
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 대화 기록 (이전 대화를 함께 보내야 챗봇이 기억함)
messages = [
    {"role": "system", "content": "너는 친절한 도우미야. 한국어로 대답해."}
]

# 시작 배너 (아스키 아트)
print(colored(pyfiglet.figlet_format("Groq Chat"), "cyan"))
print("챗봇을 시작합니다. 끝내려면 exit 를 입력하세요.")

while True:
    user_input = input("\n나: ").strip()

    if user_input.lower() in ("exit", "quit", "종료"):
        print("대화를 종료합니다.")
        break
    if not user_input:  # 빈 입력은 건너뛰기
        continue

    messages.append({"role": "user", "content": user_input})

    # 질문 보내기
    res = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
    )
    answer = res.choices[0].message.content

    # 답변도 기록에 추가해야 다음 질문에서 기억함
    messages.append({"role": "assistant", "content": answer})

    print(colored(f"챗봇: {answer}", "red"))
