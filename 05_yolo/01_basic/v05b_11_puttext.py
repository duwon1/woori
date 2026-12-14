import cv2
from ultralytics import YOLO

#1 모델 로드
model = YOLO("yolo11n.pt")

#2 CCTV 연결
url = "https://webcctv.its.ulsan.kr:7083/server1/live/A0049_01/SELF/playlist.m3u8"
cap = cv2.VideoCapture(url)

#3 프레임을 하나씩 읽어서 추론
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    results = model(frame, verbose=False, iou=0.7)
    annotated = results[0].plot()

    # 사람 수, 자동차 수 세기 (0: person, 2: car)
    classes = results[0].boxes.cls.tolist()
    person_count = classes.count(0)
    car_count = classes.count(2)

    #4 화면에 글자 쓰기
    cv2.putText(
        annotated,                                     # 글자를 쓸 이미지
        f"person: {person_count}  car: {car_count}",   # 내용 (한글은 깨짐)
        (20, 40),                                      # 위치 (x, y): 글자의 왼쪽 아래
        cv2.FONT_HERSHEY_SIMPLEX,                      # 글꼴
        1,                                             # 크기
        (0, 255, 0),                                   # 색 (B, G, R) → 초록
        2,                                             # 두께
    )

    cv2.imshow("YOLO", annotated)

    if cv2.waitKey(1) & 0xFF == ord("q"):  # q를 누르면 종료
        break

#5 정리
cap.release()
cv2.destroyAllWindows()
print("끝")
