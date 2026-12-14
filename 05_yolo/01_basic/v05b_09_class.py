from ultralytics import YOLO

#모델로드
model = YOLO("yolo11n.pt")

# 모델 추론
model(
    "05_yolo/01_basic/yolo_09_input.jpg", 
    save=True,
    classes=[0, 2],  # 0: person, 2: car
    iou=0.01
)
      
