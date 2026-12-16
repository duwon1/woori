# SAHI 기본 추론: 사진을 통째로 한 번만 보기 (12번과 비교용)
from sahi import AutoDetectionModel
from sahi.predict import get_prediction

detection_model = AutoDetectionModel.from_pretrained(
    model_type="ultralytics",
    model_path="yolo11n.pt",
    confidence_threshold=0.4,  # 40% 이상 확신할 때만 탐지
)
image_path = "05_yolo/02_advance/demo_data/small-vehicles1.jpeg"  # 10번에서 받은 파일

results = get_prediction(image_path, detection_model)
results.export_visuals(export_dir="05_yolo/02_advance/sahi_output/", file_name="result_org")

print(f"탐지 수: {len(results.object_prediction_list)}")
