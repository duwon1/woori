# 마우스로 클릭해서 영역 좌표 뽑기 (07번의 region_points에 사용)
# 좌상 -> 좌하 -> 우하 -> 우상 순서로 클릭
import cv2

cap = cv2.VideoCapture("http://210.99.70.120:1935/live/cctv013.stream/playlist.m3u8")
points = []


def mouse_callback(event, x, y, flags, param):
    """왼쪽 클릭한 좌표를 저장하고 출력한다."""
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x, y))
        print(f"클릭한 좌표: {(x, y)}")


cv2.namedWindow("GET_X_Y", cv2.WINDOW_NORMAL)
cv2.setMouseCallback("GET_X_Y", mouse_callback)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break
    frame = cv2.resize(frame, (640, 480))  # 좌표 기준 크기 맞추기
    cv2.imshow("GET_X_Y", frame)
    if cv2.waitKey(20) & 0xFF == ord("q"):  # q를 누르면 종료
        break

cap.release()
cv2.destroyAllWindows()

print(f"전체 좌표: {points}")
