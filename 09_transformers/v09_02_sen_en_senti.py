from transformers import pipeline

# 감정 분석 파이프라인: 모델 + 토크나이저 + 후처리를 한 번에 (처음 한 번만 다운로드)
classifier = pipeline("sentiment-analysis")  # 기본 모델: distilbert-sst2

text = "I'm feeling really great today"
# text = "I'm having a hard time today"   # 부정 예시

results = classifier(text)  # [{'label': ..., 'score': ...}]

print(f"감정 분석 결과 : {results[0]['label']}")    # POSITIVE 또는 NEGATIVE
print(f"감정 분석 점수 : {results[0]['score']:.4f}")  # 0~1, 1에 가까울수록 확신
