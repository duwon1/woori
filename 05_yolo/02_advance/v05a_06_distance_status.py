import math
from itertools import combinations

import cv2
from ultralytics import YOLO

#1 모델 로드
model = YOLO("yolo11n.pt")

#2 영상 파일 연결
cap = cv2.VideoCapture("05_yolo/02_advance/people_distance.mp4")

if not cap.isOpened():
    print("영상을 열 수 없어요")

DANGER_LIMIT = 200   # 중심 사이 거리가 이 픽셀보다 가까우면 위험
WARNING_LIMIT = 300  # 이 픽셀보다 가까우면 주의
last_status = None   # 직전에 출력한 내용

cv2.namedWindow("Distance Status", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Distance Status", 540, 960)

#3 프레임을 하나씩 읽어서 검사
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    results = model(frame, classes=[0], verbose=False)  # 0: person
    boxes = results[0].boxes.xyxy.int().tolist()        # [x1, y1, x2, y2] 목록
    centers = [((x1 + x2) // 2, (y1 + y2) // 2) for x1, y1, x2, y2 in boxes]

    #4 모든 두 사람 짝의 거리 계산
    danger = set()   # 위험한 사람의 번호
    warning = set()  # 주의할 사람의 번호
    lines = []       # 가까운 짝을 잇는 선 (점1, 점2, 색)
    for i, j in combinations(range(len(centers)), 2):
        gap = math.dist(centers[i], centers[j])
        if gap < DANGER_LIMIT:
            danger.update([i, j])
            lines.append((centers[i], centers[j], (0, 0, 255)))
        elif gap < WARNING_LIMIT:
            warning.update([i, j])
            lines.append((centers[i], centers[j], (0, 165, 255)))
    warning -= danger  # 위험인 사람은 주의에서 제외
    safe = len(boxes) - len(danger) - len(warning)

    #5 상태 표시 (색은 B, G, R)
    for i, (x1, y1, x2, y2) in enumerate(boxes):
        if i in danger:
            status, color = "DANGER", (0, 0, 255)     # 빨강
        elif i in warning:
            status, color = "WARNING", (0, 165, 255)  # 주황
        else:
            status, color = "SAFE", (0, 255, 0)       # 초록
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        cv2.putText(frame, status, (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

    for p1, p2, color in lines:
        cv2.line(frame, p1, p2, color, 2)

    text = f"DANGER: {len(danger)}  WARNING: {len(warning)}  SAFE: {safe}"
    cv2.putText(frame, text, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

    #6 터미널 출력 (숫자가 바뀔 때만)
    if text != last_status:
        print(text)
        last_status = text

    cv2.imshow("Distance Status", frame)

    key = cv2.waitKey(30) & 0xFF
    if key == ord("q"):        # q: 종료
        break
    if key == ord(" "):        # 스페이스바: 일시정지
        cv2.waitKey(0)

#7 정리
cap.release()
cv2.destroyAllWindows()
print("끝")
