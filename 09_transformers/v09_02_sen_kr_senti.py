from transformers import pipeline

# 다국어 감정 분석 모델: 결과가 5단계 (Very Negative ~ Very Positive)
classifier = pipeline("sentiment-analysis", model="tabularisai/multilingual-sentiment-analysis")

text = "오늘 정말 기분이 좋아"
# text = "오늘은 너무 힘든 하루였어"

results = classifier(text)

print(f"감정 분석 결과 : {results[0]['label']}")
print(f"감정 분석 점수 : {results[0]['score']:.4f}")
