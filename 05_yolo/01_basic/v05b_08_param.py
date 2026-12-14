from ultralytics import YOLO

#모델로드
model = YOLO("yolo11n.pt")

# 모델 추론
model(
    "05_yolo/01_basic/street.jpg", 
    conf=0.8,
    save=True,
    max_det=3
)
      
