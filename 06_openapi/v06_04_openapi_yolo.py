import cv2
from ultralytics import YOLO
from v06_03_openapi_def import its_cctv

# 비디오 경로 설정
test_url = its_cctv(100)
cap = cv2.VideoCapture(test_url)

# 모델 로드
model = YOLO("yolo11n.pt")

# 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    # 모델 추론
    results = model(frame)

    # 윈도우 창 생성
    cv2.namedWindow("its_yolo", cv2.WINDOW_NORMAL)
    cv2.imshow("its_yolo", results[0].plot())

    # q누르면 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 자원 해제
cap.release()
cv2.destroyAllWindows()