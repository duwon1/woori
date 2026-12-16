# 07. Groq

Groq API 로 터미널 챗봇 만들기.

| 파일 | 내용 |
|---|---|
| `v07_02_basic_call.py` | 질문 한 번 보내고 답 받기 |
| `v07_03_chatbot_1.py` | 대화 기록을 쌓아 이어서 대화 |
| `v07_03_cheatbot_2.py` | 스트리밍 출력, 색 구분, `/reset`, `<br>` 태그 정리 |
| `v07_04_chatbot_lab.py` | 역할 선택(`/persona`), `temperature` 변경(`/temp`) |

## 설치
```bash
pip install groq python-dotenv termcolor pyfiglet
```

## 설정과 실행
`woori/.env` 에 키를 적는다 (GitHub 에 올리지 않는다).
```
GROQ_API_KEY=gsk_본인키
```
```bash
conda activate llm
python 07_groq/v07_04_chatbot_lab.py
```
