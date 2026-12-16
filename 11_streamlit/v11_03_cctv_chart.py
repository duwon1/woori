import streamlit as st
from ultralytics import YOLO
import cv2
import pandas as pd

# 1. 화면 구성: 위에는 영상, 아래에는 그래프
frame_box = st.empty()
chart_box = st.empty()


# 2. 모델은 한 번만 불러와 재사용
@st.cache_resource
def load_model():
    return YOLO("yolo11n.pt")


model = load_model()

# 3. CCTV 연결
cap = cv2.VideoCapture("http://210.99.70.120:1935/live/cctv013.stream/playlist.m3u8")

# 4. 프레임마다 탐지해서 영상과 그래프를 갱신
while cap.isOpened():
    ok, frame = cap.read()
    if not ok:
        st.warning("CCTV FRAME ERROR")
        break

    result = model(frame)[0]
    labels = [model.names[int(c)] for c in result.boxes.cls]  # 클래스 번호 -> 이름
    frame_box.image(result.plot(), channels="BGR")

    # dtype=str: 탐지가 0개여도 오류가 나지 않음
    counts = pd.Series(labels, dtype=str).value_counts()
    chart_box.bar_chart(counts)

# 5. 연결 해제
cap.release()
