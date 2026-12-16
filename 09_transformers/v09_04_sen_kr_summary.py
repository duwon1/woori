from transformers import pipeline

# 한국어 요약 모델
summarizer = pipeline("summarization", model="eenzeenee/t5-base-korean-summarization")

text = """
인공지능은 사람의 학습과 추론 능력을 컴퓨터로 구현하는 기술이다.
최근에는 대규모 언어 모델이 발전하면서 번역, 요약, 질의응답 같은 다양한 작업을 하나의 모델로 처리할 수 있게 되었다.
기업들은 고객 상담, 문서 작성, 코드 작성 등에 인공지능을 도입해 업무 시간을 줄이고 있다.
하지만 사실과 다른 내용을 그럴듯하게 만들어 내는 문제와 개인정보 보호 문제도 함께 제기되고 있다.
"""

summary = summarizer(
    "summarize: " + text,  # 이 모델은 앞에 작업 지시(prefix)를 붙여야 함
    min_length=10,
    max_length=64,
    do_sample=False,
)

print(f"요약된 문장 : {summary[0]['summary_text']}")
