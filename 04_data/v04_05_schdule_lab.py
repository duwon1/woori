import os
import cv2
from datetime import datetime
import schedule
import time

# 상황 : 고객사마다 다른 데이터 수집 일정어 맞추소 스케쥴링 해보기

#사진 캡쳐 간격 설정
interval_time = 5

def capture_images():
    # 1. 사진을 저장할 폴더 준비
    save_dir = "04_data/captured_images"
    os.makedirs(save_dir, exist_ok=True) #폴더 없으면 생성
    # 2. 카메라 ON
    cap = cv2.VideoCapture(0)
    # 3. 사진 한장 찍기
    success, frame = cap.read()  # success=True면 성공, frame=찍힌 이미지
    if success:
        # 사진 파일명: 찍은 시간을 쓰면 여러 장을 찍어도 이름이 겹치지 않아요
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")  # 예: 20260510_143022
        file_path = os.path.join(save_dir, f"result_{timestamp}.jpg")

        # 파일로 저장
        cv2.imwrite(file_path, frame)
        print(f"사진이 저장됐습니다: {file_path}")
    else:
        print("카메라를 찾을 수 없어요")

    # 4. 카메라 종료
    cap.release()

def job(days, start, end):
    now = datetime.now()
    current = now.strftime("%H:%M") # 현재시간 12:03
    if now.weekday() in days: # 원하는 요일
        if start <= current <= end: # 원하는 시간
            capture_images()

#월 = 0, 일 = 6
schedule.every(1).minutes.do(job, [0, 2, 4], "09:30", "18:15") # A사: 월수금
schedule.every(1).minutes.do(job, [1, 3], "13:00", "17:45")    # B사: 화목

print("스케줄러를 시작합니다.")

while True:
    schedule.run_pending()
    time.sleep(1)