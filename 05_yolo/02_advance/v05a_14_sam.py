# SAM: 이미지의 모든 물체를 픽셀 단위로 나누기 (처음 실행 때 큰 가중치를 받음)
import time

from ultralytics import SAM

model = SAM("sam_b.pt")
print("SAM 모델 로드 완료")

image_path = "05_yolo/01_basic/street.jpg"

start_time = time.time()
model(image_path, save=True)  # 결과는 runs/segment/ 아래에 저장
print(f"총 추론 시간: {time.time() - start_time:.2f}초")
