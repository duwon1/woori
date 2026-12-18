# woori

교육과정 수업 기록과 실습 코드를 모아두는 저장소.
수업하는 날마다 해당 폴더의 `README.md`에 날짜별로 이어서 적는다.

## 폴더

| 폴더 | 내용 |
|---|---|
| [01_vscode](01_vscode) | VS Code 확장, 단축키 |
| [02_anaconda](02_anaconda) | 가상환경, 라이브러리 설치 |
| [03_python](03_python) | 파이썬 기초 문법 |
| [04_data](04_data) | 웹캠 촬영, 스케줄러 자동 수집, 이미지 증강 |
| [05_yolo](05_yolo) | YOLO 기초 (분류, 탐지, 포즈, 세그멘테이션), 영상 추론, 추적, 거리 계산 |
| [06_openapi](06_openapi) | 공공 API (CCTV, 날씨, 장소 검색 등) |
| [07_groq](07_groq) | Groq API 챗봇 |
| [08_huggingface](08_huggingface) | 허깅페이스 LLM, 이미지 생성 |
| [09_transformers](09_transformers) | 문장 유사도, 감정 분석, 생성, 요약 |
| [10_ocr](10_ocr) | Tesseract 로 이미지 속 글자 읽기 |
| [11_streamlit](11_streamlit) | YOLO 탐지 웹 화면 |
| [12_gradio](12_gradio) | 인사, 번역, YOLO 탐지 웹앱 |
| [14_claude](14_claude) | Claude Code 전역 지침 (`global_CLAUDE.md`) |

## 환경
- Python 3.11
- conda 환경 `py311` (01~06, 11, 12): `ultralytics`, `opencv-python`, `schedule`, `pillow`, `matplotlib`, `pandas`, `streamlit`, `gradio`, `deep-translator`
- conda 환경 `llm` (07~10): `groq`, `huggingface_hub`, `transformers`, `sentence-transformers`, `pytesseract`, `python-dotenv`
- API 키는 `.env` 나 `api_config.py` 에 두고 저장소에 올리지 않는다.

## 수업 기록

### 2026-12-18
- Claude Code 지침: 전역 지침은 [`14_claude/global_CLAUDE.md`](14_claude/global_CLAUDE.md) (`~/.claude/CLAUDE.md` 사본), 지역 지침은 루트 [`CLAUDE.md`](CLAUDE.md)
- 과제 저장소
  - skill: [duwon1/break-app](https://github.com/duwon1/break-app)
  - hook: [duwon1/commit-gate](https://github.com/duwon1/commit-gate)
  - agent: [duwon1/diff-deslop](https://github.com/duwon1/diff-deslop)
  - plugin (MCP): [duwon1/dep-radar](https://github.com/duwon1/dep-radar)

### 2026-12-17
- Gradio: `gr.Interface` 로 인사, 번역, YOLO 탐지 웹앱 만들기
- `gr.Blocks` 로 세 앱을 탭으로 합치고 `share=True` 로 공개 주소 만들기
- 파이썬 문자열 포매팅: f-string, `+`, `format()`, `%`

### 2026-12-16
- 허깅페이스: `InferenceClient` 로 DeepSeek 대화, FLUX.1-dev 이미지 생성
- Transformers: 영어/한국어 모델로 문장 유사도, 감정 분석, 텍스트 생성, 요약
- OCR: Tesseract 로 영어, 한글 읽기
- Streamlit: CCTV 탐지 화면과 객체 수 막대 그래프

### 2026-12-15
- Groq API 챗봇: 대화 기억, 스트리밍, 역할(페르소나)과 temperature
- OpenAPI: CCTV 주소 함수, YOLO 연결
- 그동안 빠진 01~06 챕터 보충

## 메모
- 모델 가중치(`*.pt`)와 결과 이미지(`result*.jpg`)는 저장소에 올리지 않는다. 코드를 실행하면 가중치는 자동으로 받아진다.
