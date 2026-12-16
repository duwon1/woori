# FPS 비교: PT 모델과 OpenVINO 모델을 한 번씩 돌려서 비교
import time

import cv2
from ultralytics import YOLO

model = YOLO("yolo11n.pt")
# model = YOLO("yolo11n_openvino_model/")  # 16번 실행 후, 위 줄 대신 사용

cap = cv2.VideoCapture("05_yolo/02_advance/people_distance.mp4")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    start_time = time.perf_counter()  # 짧은 시간 재기에는 perf_counter
    results = model(frame, verbose=False, imgsz=(640, 640))  # 두 모델의 입력 크기를 같게
    fps = 1 / (time.perf_counter() - start_time)

    annotated = results[0].plot()
    cv2.putText(annotated, f"{fps:.1f} FPS", (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 3)

    cv2.namedWindow("YOLO FPS", cv2.WINDOW_NORMAL)
    cv2.imshow("YOLO FPS", annotated)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
