import cv2
from ultralytics import YOLO

#1 모델 로드
model = YOLO("yolo11n.pt")

#2 CCTV 연결
url = "https://webcctv.its.ulsan.kr:7083/server1/live/A0049_01/SELF/playlist.m3u8"
cap = cv2.VideoCapture(url)

# 창 크기 조절 가능하게 만들기 (WINDOW_NORMAL)
cv2.namedWindow("YOLO Track", cv2.WINDOW_NORMAL)
cv2.resizeWindow("YOLO Track", 1280, 720)  # 처음 창 크기 (가로, 세로)

#3 프레임을 하나씩 읽어서 추적
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    # persist=True: 이전 프레임의 객체를 기억해서 같은 객체에 같은 ID를 붙임
    results = model.track(frame, persist=True, verbose=False)
    annotated = results[0].plot()

    cv2.imshow("YOLO Track", annotated)

    if cv2.waitKey(1) & 0xFF == ord("q"):  # q를 누르면 종료
        break

#4 정리
cap.release()
cv2.destroyAllWindows()
print("끝")
