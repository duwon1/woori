# FastSAM: 글자로 지정한 물체만 잘라내기
import cv2
from ultralytics import FastSAM

source = "05_yolo/01_basic/dog.jpg"
model = FastSAM("FastSAM-s.pt")

results = model(source, texts="dog")

output_path = "05_yolo/02_advance/result_fastsam.jpg"
cv2.imwrite(output_path, results[0].plot())
print(f"결과 이미지 저장: {output_path}")
