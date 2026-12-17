# 12. Gradio

파이썬 함수에 웹 화면을 붙이는 도구.

| 파일 | 내용 |
|---|---|
| `v12_02_hello.py` | 이름을 넣으면 인사 (`gr.Interface`) |
| `v12_03_translate.py` | 영어 -> 한국어 번역 |
| `v12_04_yolo.py` | 사진을 올리면 YOLO 탐지 |
| `v12_05_blocks.py` | 위 3개를 탭으로 합친 앱 (`gr.Blocks`) |

## 설치와 실행
```bash
pip install gradio deep-translator ultralytics
python 12_gradio/v12_05_blocks.py
```
- 실행은 `woori` 폴더에서 한다 (`conda activate py311`).
- 터미널에 나오는 `http://127.0.0.1:7860` 주소를 브라우저에서 연다.
- 끝낼 때는 `Ctrl+C`.
- 번역은 구글이 차단될 때가 있어 `MyMemoryTranslator` 를 쓴다 (IP당 하루 5,000자).
- `launch(share=True)` 는 내 컴퓨터를 인터넷 공개 주소로 열어 주므로 필요할 때만 쓴다.
