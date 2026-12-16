from groq import Groq
import os
from dotenv import load_dotenv
from termcolor import colored

# 키 환경변수로 불러오기
load_dotenv()

# groq 클라이언트 생성
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 질문 보내기
res = client.chat.completions.create(
    # 사용 모델
    model="openai/gpt-oss-20b",
    # 보낼 질문
    messages=[{
        "role":"user",
        "content":""
    }]
)

# 답변 출력
print(colored(res.choices[0].message.content, "red"))