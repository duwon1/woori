# 자동 라벨링: YOLO-World가 박스를 먼저 그리고 사람은 검수만 한다
from ultralytics import YOLOWorld

model = YOLOWorld("yolov8s-worldv2.pt")  # 글자로 클래스를 지정할 수 있는 탐지 모델

# 1. 박스를 YOLO 형식 txt로 저장 (runs/detect/.../labels/)
#    형식: 클래스번호 중심x 중심y 너비 높이 (이미지 크기에 대한 0~1 비율)
model.predict("05_yolo/01_basic/street.jpg", save=True, save_txt=True)

# 2. classes.txt: 번호와 이름의 대응표 (줄 순서 = 번호)
names = model.names
with open("04_data/classes.txt", "w", encoding="utf-8") as f:
    for number in names:
        f.write(names[number] + "\n")
print("classes.txt 저장 완료")
