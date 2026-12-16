# SAHI 슬라이싱 추론: 사진을 작은 타일로 잘라서 보기
from sahi import AutoDetectionModel
from sahi.predict import get_sliced_prediction

detection_model = AutoDetectionModel.from_pretrained(
    model_type="ultralytics",
    model_path="yolo11n.pt",
    confidence_threshold=0.4,  # 40% 이상 확신할 때만 탐지
)
image_path = "05_yolo/02_advance/demo_data/small-vehicles1.jpeg"  # 10번에서 받은 파일

results = get_sliced_prediction(
    image_path,
    detection_model,
    slice_height=200,          # 타일 높이
    slice_width=200,           # 타일 너비
    overlap_height_ratio=0.1,  # 세로 겹침 10%
    overlap_width_ratio=0.1,   # 가로 겹침 10%
)
results.export_visuals(export_dir="05_yolo/02_advance/sahi_output/")

print(f"탐지 수: {len(results.object_prediction_list)}")
