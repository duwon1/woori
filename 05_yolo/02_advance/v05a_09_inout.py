# 출입 카운팅: 선을 넘는 객체를 IN / OUT으로 세기
import cv2
from ultralytics import solutions

cap = cv2.VideoCapture("http://210.99.70.120:1935/live/cctv013.stream/playlist.m3u8")

count_points = [(234, 407), (620, 340)]  # 점 2개 = 선 1개 (640x480 기준)

counter = solutions.ObjectCounter(
    model="yolo11n.pt",
    show=False,
    region=count_points,
)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break
    frame = cv2.resize(frame, (640, 480))  # 좌표 기준 크기 맞추기
    results = counter(frame)
    cv2.imshow("IN/OUT COUNT", results.plot_im)
    if cv2.waitKey(1) & 0xFF == ord("q"):  # q를 누르면 종료
        break

cap.release()
cv2.destroyAllWindows()
