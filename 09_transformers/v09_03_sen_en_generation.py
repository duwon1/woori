from transformers import pipeline

# GPT-2: 입력한 문장 뒤를 이어서 써줌 (영어 전용)
generator = pipeline("text-generation", model="gpt2")

answer = input("생성 문장을 입력해주세요 : ")

result = generator(
    answer,
    max_new_tokens=50,       # 새로 만들 토큰 수
    num_return_sequences=1,  # 후보 개수
    truncation=True,         # 입력이 너무 길면 자르기
)

print(result[0]["generated_text"])
