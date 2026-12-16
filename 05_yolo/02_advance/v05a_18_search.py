# 이미지 검색 웹앱: 실행 후 브라우저에서 http://127.0.0.1:5000 접속
# 실행: python 05_yolo/02_advance/v05a_18_search.py
from ultralytics import solutions

app = solutions.SearchApp(
    # data="path/to/img/directory",  # 내 사진 폴더 (선택)
    device="cpu",  # GPU가 있으면 "cuda"
)
app.run(debug=False)
