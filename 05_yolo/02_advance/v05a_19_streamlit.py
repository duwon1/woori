# Streamlit 웹 화면으로 YOLO 실행
# 실행: streamlit run 05_yolo/02_advance/v05a_19_streamlit.py  (python 으로 실행하면 안 됨)
from ultralytics import solutions

inf = solutions.Inference(model="yolo11n.pt")
inf.inference()
