# 09. Transformers

`pipeline` 과 임베딩 모델로 문장을 다루는 실습.

| 파일 | 내용 | 모델 |
|---|---|---|
| `v09_01_sen_en_similar.py` / `kr` | 문장 유사도 | all-MiniLM-L6-v2 / jhgan/ko-sroberta-multitask |
| `v09_02_sen_en_senti.py` / `kr` | 감정 분석 | distilbert-sst2 / tabularisai/multilingual-sentiment-analysis |
| `v09_03_sen_en_generation.py` / `kr` | 텍스트 생성 | gpt2 / skt/kogpt2-base-v2 |
| `v09_04_sen_en_summary.py` / `kr` | 요약 | t5-small / eenzeenee/t5-base-korean-summarization |
| `v09_05_summary_translate.py` | 요약 후 한국어 번역 | t5-small + MyMemory |

## 설치
```bash
pip install "transformers<5" "sentence-transformers<6" torch sentencepiece deep-translator
```

- 처음 실행할 때 모델을 내려받아서 오래 걸린다. 두 번째부터는 저장된 것을 쓴다.
- `v09_03` 은 터미널에서 시작 문장을 입력한다.
