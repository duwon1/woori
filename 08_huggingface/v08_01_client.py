import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# .env 의 HF_TOKEN 을 환경변수로 불러옴
load_dotenv()

# provider="auto": 모델을 돌려주는 서버를 자동으로 선택
client = InferenceClient(provider="auto", api_key=os.getenv("HF_TOKEN"))

print("클라이언트 생성 완료" if os.getenv("HF_TOKEN") else "HF_TOKEN 이 없습니다. .env 를 확인하세요.")
