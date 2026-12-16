# 속도 추정: 차량 속도를 km/h로 표시
import cv2
from ultralytics import solutions

cap = cv2.VideoCapture("http://210.99.70.120:1935/live/cctv013.stream/playlist.m3u8")

speed = solutions.SpeedEstimator(
    model="yolo11n.pt",
    show=False,
    max_speed=120,        # 최대 속도 상한 (km/h)
    meter_per_pixel=0.5,  # 1픽셀이 몇 m인지. 카메라마다 직접 재야 정확함
    classes=[2],          # 2: car
    line_width=2,
)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break
    results = speed(frame)
    cv2.imshow("SPEED", results.plot_im)
    if cv2.waitKey(5) & 0xFF == ord("q"):  # q를 누르면 종료
        break

cap.release()
cv2.destroyAllWindows()
