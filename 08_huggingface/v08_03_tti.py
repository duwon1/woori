import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# .env 의 HF_TOKEN 을 환경변수로 불러옴
load_dotenv()

client = InferenceClient(provider="auto", api_key=os.environ["HF_TOKEN"])

# 1단계: 만들 이미지 설명 입력 (영어로 쓰면 품질이 좋아짐)
prompt = input("생성할 이미지를 설명해주세요. : ")

# 2단계: 글 -> 이미지. 결과는 PIL.Image 객체
image = client.text_to_image(
    prompt,
    model="black-forest-labs/FLUX.1-dev",
)

# 3단계: 파일로 저장 (확장자로 형식이 정해짐)
image.save("08_huggingface/tti_result.jpg")
print("저장 완료: 08_huggingface/tti_result.jpg")
