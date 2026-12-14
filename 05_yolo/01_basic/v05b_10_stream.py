import cv2
from ultralytics import YOLO

#1 모델 로드
model = YOLO("yolo11n.pt")

#2 CCTV 연결
url = "https://webcctv.its.ulsan.kr:7083/server1/live/A0049_01/SELF/playlist.m3u8"
cap = cv2.VideoCapture(url)

#3 프레임을 하나씩 읽어서 추론
while cap.isOpened():
    success, frame = cap.read()  # success: 읽기 성공 여부, frame: 이미지 한 장
    if not success:
        break

    results = model(frame, verbose=False)
    cv2.imshow("YOLO", results[0].plot())

    if cv2.waitKey(1) & 0xFF == ord("q"):  # q를 누르면 종료
        break

#4 정리
cap.release()
cv2.destroyAllWindows()
print("끝")
