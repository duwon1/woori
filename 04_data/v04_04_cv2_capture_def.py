import os
import cv2
from datetime import datetime

#03번 코드를 함수로 만들기
def capture_images():
    result = True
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
        result = False

    # 4. 카메라 종료
    cap.release()
    return result

if capture_images():
    print("캡쳐 성공")
else:
    print("실패")