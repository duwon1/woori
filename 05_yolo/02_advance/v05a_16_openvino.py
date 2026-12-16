# YOLO 모델을 OpenVINO 형식으로 변환 (설치: pip install openvino)
from ultralytics import YOLO

model = YOLO("yolo11n.pt")
model.export(format="openvino")  # yolo11n_openvino_model/ 폴더가 생김
