from ultralytics import YOLO

# 모델 로드
model = YOLO("yolo11n.pt")

# 모델추론
model("05_yolo/01_basic/street.jpg", save=True)