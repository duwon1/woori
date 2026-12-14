import cv2
from ultralytics import solutions

#1 CCTV 연결 (울산)
url = "https://webcctv.its.ulsan.kr:7083/server1/live/A0049_01/SELF/playlist.m3u8"
cap = cv2.VideoCapture(url)

#2 히트맵 도구 준비
heatmap = solutions.Heatmap(
    model="yolo11n.pt",
    colormap=cv2.COLORMAP_JET,  # 많이 지나간 곳은 빨강, 적게 지나간 곳은 파랑
    show=False,                 # 화면 표시는 아래에서 직접
    verbose=False,
)

cv2.namedWindow("Heatmap", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Heatmap", 1280, 720)

#3 프레임을 하나씩 읽어서 히트맵 그리기
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    results = heatmap(frame)
    cv2.imshow("Heatmap", results.plot_im)

    if cv2.waitKey(1) & 0xFF == ord("q"):  # q를 누르면 종료
        break

#4 정리
cap.release()
cv2.destroyAllWindows()
print("끝")
