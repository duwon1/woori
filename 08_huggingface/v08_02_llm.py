import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

# .env 의 HF_TOKEN 을 환경변수로 불러옴 (이게 없으면 KeyError)
load_dotenv()

client = InferenceClient(
    api_key=os.environ["HF_TOKEN"],
)

q = input("질문 : ")

completion = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V3.2",
    messages=[{"role": "user", "content": q}],
)

print(completion.choices[0].message)