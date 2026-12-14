import cv2
from ultralytics import solutions

#1 거리 계산 도구 준비
distance = solutions.DistanceCalculation(
    model="yolo11n.pt",
    classes=[0],    # 0: person
    show=False,     # 화면 표시는 아래에서 직접
    verbose=False,
)

#2 영상 파일 연결
cap = cv2.VideoCapture("05_yolo/02_advance/people_distance.mp4")

if not cap.isOpened():
    print("영상을 열 수 없어요")

# 창을 만들고 마우스 클릭 연결 (왼쪽 클릭: 사람 선택, 오른쪽 클릭: 선택 취소)
cv2.namedWindow("Distance", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Distance", 540, 960)
cv2.setMouseCallback("Distance", distance.mouse_event_for_distance)

#3 프레임을 하나씩 읽어서 거리 계산
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    results = distance(frame)
    cv2.imshow("Distance", results.plot_im)

    key = cv2.waitKey(30) & 0xFF
    if key == ord("q"):        # q: 종료
        break
    if key == ord(" "):        # 스페이스바: 일시정지, 아무 키나 누르면 다시 재생
        cv2.waitKey(0)

#4 정리
cap.release()
cv2.destroyAllWindows()
print("끝")
