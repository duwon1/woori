import cv2
from ultralytics import solutions

#1 블러 도구 준비 (얼굴 모델)
blurrer = solutions.ObjectBlurrer(
    model="05_yolo/02_advance/yolov11n-face.pt",
    blur_ratio=0.9,    # 0.1 ~ 1.0, 클수록 더 흐리게
    show=False,
    verbose=False,
)

#2 영상 파일 연결
cap = cv2.VideoCapture("05_yolo/02_advance/people_distance.mp4")

if not cap.isOpened():
    print("영상을 열 수 없어요")

cv2.namedWindow("Blur", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Blur", 540, 960)

#3 프레임을 하나씩 읽어서 블러 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:  # 영상이 끝나면 종료
        break

    results = blurrer(frame)
    cv2.imshow("Blur", results.plot_im)

    if cv2.waitKey(1) & 0xFF == ord("q"):  # q를 누르면 종료
        break

#4 정리
cap.release()
cv2.destroyAllWindows()
print("끝")
