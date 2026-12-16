# 영역 카운팅: 다각형 안에 들어온 객체만 세기
import cv2
from ultralytics import solutions

cap = cv2.VideoCapture("http://210.99.70.120:1935/live/cctv013.stream/playlist.m3u8")

# 영역 좌표 (640x480 기준). 키를 추가하면 영역을 여러 개 만들 수 있음
region_points = {
    "region-01": [(192, 175), (180, 410), (439, 386), (273, 168)],
}

region = solutions.RegionCounter(
    model="yolo11n.pt",
    show=False,
    region=region_points,
    conf=0.1,  # CCTV 화질이 낮아서 기준을 낮춤
)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break
    frame = cv2.resize(frame, (640, 480))  # 좌표 기준 크기 맞추기
    results = region(frame)
    cv2.imshow("REGION", results.plot_im)
    if cv2.waitKey(1) & 0xFF == ord("q"):  # q를 누르면 종료
        break

cap.release()
cv2.destroyAllWindows()
