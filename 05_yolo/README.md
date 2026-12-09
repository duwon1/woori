# 05. YOLO 기초

Ultralytics YOLO11으로 이미지 분류, 객체 탐지, 포즈, 세그멘테이션을 차례로 돌려봤다.

---

## 2026-12-09 (수)

### 오늘 한 것
같은 코드 틀에서 모델 이름만 바꿔가며 네 가지 작업을 돌려봤다. 코드는 `01_basic/`에 있다.

| 파일 | 작업 | 모델 | 이미지 | 결과 파일 |
|---|---|---|---|---|
| `v05b_02_cls.py` | 분류 | `yolo11n-cls.pt` | `dog.jpg` | `result_image.jpg` |
| `v05b_03_det.py` | 탐지 | `yolo11n.pt` | `street.jpg` | `result_det.jpg` |
| `v05_04_pose.py` | 포즈 | `yolo11n-pose.pt` | `people.jpg` | `result_pose.jpg` |
| `v05_05_seg.py` | 세그멘테이션 | `yolo11n-seg.pt` | `street.jpg` | `result_seg.jpg` |

파일 이름이 `v05b_`와 `v05_`로 섞여 있는데, 나중에 시간 나면 맞춰야겠다.

### 기본 코드 흐름
네 파일 모두 이 순서다.

```python
import cv2
from ultralytics import YOLO

#1 모델 로드
model = YOLO("yolo11n.pt")

#2 모델 추론
results = model("05_yolo/01_basic/street.jpg")

#3 결과 시각화
result_image = results[0].plot()

#4 결과 이미지 저장
cv2.imwrite("./result_det.jpg", result_image)
print("끝")
```

작업이 바뀌어도 모델 파일명만 바꾸면 됐다.

### 모델 이름 정리
| 작업 | 모델 이름 | 결과 |
|---|---|---|
| 분류 | `yolo11n-cls.pt` | 이미지 전체에 대한 클래스 하나 |
| 탐지 | `yolo11n.pt` | 박스 + 클래스 |
| 포즈 | `yolo11n-pose.pt` | 사람 박스 + 관절 위치 |
| 세그멘테이션 | `yolo11n-seg.pt` | 객체 모양대로 마스크 |

- 탐지 모델에는 `-det`가 안 붙는다. `yolo11n-det.pt`는 없다. 처음에 이걸로 쓰려다가 알게 됐다.
- 크기는 `n < s < m < l < x` 순서로 커진다. 클수록 정확하지만 느리다.
- 가중치 파일이 없으면 처음 실행할 때 알아서 다운로드된다.

### 해보면서 느낀 점
- **분류가 이상하게 나왔다.** 강아지 사진을 넣었는데 북극곰(`ice bear`)이라고 나왔다. 분류 모델은 ImageNet 1000개 클래스 중에 하나만 골라서 그렇다. 흰 강아지가 북극곰이랑 비슷해 보인 것 같다. 가장 작은 `n` 모델이라 더 그랬을 수 있다. 상위 5개 확률을 뽑아보면 원인을 더 확실히 알 수 있다.
- **탐지는 잘 됐다.** 버스 사진에서 사람 4명, 버스 1대를 찾았다. 사람이 아주 많은 사진은 21명까지 찾았다.
- **포즈는 사진이 중요하다.** 사람이 작고 빽빽하면 뼈대를 보기 어렵다. 사람이 크고 서로 안 겹치는 사진이 확인하기 좋았다.
- **세그멘테이션**은 사람 6명, 버스 3대를 윤곽대로 따냈다.

한 줄 정리: 분류는 "뭐냐", 탐지는 "어디에 뭐가", 세그멘테이션은 "정확히 어느 픽셀", 포즈는 "관절이 어디".

### 막혔던 것
| 증상 | 원인 | 해결 |
|---|---|---|
| `No module named 'cv2'` | `cv2`, `ultralytics`가 설치 안 된 파이썬으로 실행됨 | `Ctrl+Shift+P` → `Python: Select Interpreter` → `py311` 선택 |
| `FileNotFoundError ... does not exist` | 이미지 경로가 틀렸거나 파일이 지워짐 | 파일이 있는지, `woori` 폴더를 연 채로 실행했는지 확인 |

### VS Code 메모
- 오류를 코드 옆에 바로 보여주는 확장: Error Lens
- 줄 주석: `Ctrl+/` (한글 입력 상태면 안 될 때가 있음)
- 실행: `Ctrl+F5`, 우측 상단 ▶ 버튼
