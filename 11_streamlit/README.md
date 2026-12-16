# 11. Streamlit

파이썬만으로 웹 화면을 만드는 도구. YOLO 탐지 결과를 브라우저에 띄운다.

| 파일 | 내용 |
|---|---|
| `v11_02_cctv.py` | CCTV 실시간 탐지 화면 |
| `v11_03_cctv_chart.py` | 위에는 영상, 아래에는 탐지 개수 막대 그래프 |

## 설치와 실행
```bash
pip install streamlit ultralytics pandas
streamlit run 11_streamlit/v11_02_cctv.py
```
- 실행은 `woori` 폴더에서 한다 (`conda activate py311`).
- `python 파일.py` 가 아니라 `streamlit run` 으로 실행해야 브라우저에 화면이 뜬다.
- 끝낼 때는 터미널에서 `Ctrl+C`.
