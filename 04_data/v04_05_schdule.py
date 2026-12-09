import os
import cv2
from datetime import datetime
import schedule
import time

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

#스케쥴러 설정
schedule.every(interval_time).seconds.do(capture_images)
print(f"{interval_time}초 간격으로 데이터를 수집합니다.")

# 스케쥴러 실행
while True:
    schedule.run_pending() # 예약된 작업 실행
    time.sleep(1) # 1초 대기


