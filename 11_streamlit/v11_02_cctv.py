import streamlit as st
from ultralytics import YOLO
import cv2

# 1. 페이지 설정 (반드시 코드 맨 위)
st.set_page_config(layout="wide")
st.title("YOLO 실시간 CCTV 탐지")

# 2. 영상이 들어갈 빈 자리 (계속 덮어씀)
frame_placeholder = st.empty()

# 3. CCTV 연결
cap = cv2.VideoCapture("http://210.99.70.120:1935/live/cctv013.stream/playlist.m3u8")

# 4. 모델 로드
model = YOLO("yolo11n.pt")

# 5. 프레임을 한 장씩 읽어 탐지
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        st.warning("프레임 읽기 실패")
        break

    results = model(frame)
    annotated_frame = results[0].plot()  # 박스를 그린 이미지
    frame_placeholder.image(annotated_frame, channels="BGR")  # OpenCV 색 순서

# 6. 연결 해제
cap.release()
