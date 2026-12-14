# woori

교육과정 수업 기록과 실습 코드를 모아두는 저장소.
수업하는 날마다 해당 폴더의 `README.md`에 날짜별로 이어서 적는다.

## 폴더

| 폴더 | 내용 |
|---|---|
| [04_data](04_data) | 웹캠 촬영, 스케줄러 자동 수집, 이미지 증강 |
| [05_yolo](05_yolo) | YOLO 기초 (분류, 탐지, 포즈, 세그멘테이션), 영상 추론, 추적, 거리 계산 |

## 환경
- Python 3.11 (conda 환경 `py311`)
- `ultralytics`, `opencv-python`, `schedule`, `pillow`, `matplotlib`

## 메모
- 모델 가중치(`*.pt`)와 결과 이미지(`result*.jpg`)는 저장소에 올리지 않는다. 코드를 실행하면 가중치는 자동으로 받아진다.
