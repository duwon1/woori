# train.py — happy · sad · normal 표정 분류 학습
# 실행: conda activate yolo-cls  →  이 폴더에서 python train.py

if __name__ == "__main__":  # Windows 에서 데이터 로딩 프로세스가 학습을 또 시작하지 않게 막는 장치
    from ultralytics import YOLO

    model = YOLO("yolo11n-cls.pt")
    model.train(data="dataset_v2", epochs=50, patience=10, batch=32, imgsz=256, device=0, name="exp5")
