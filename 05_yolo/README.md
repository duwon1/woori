# 05. YOLO 기초

Ultralytics YOLO11으로 이미지 분류, 객체 탐지, 포즈, 세그멘테이션을 차례로 돌려봤다.

---

## 2026-12-15 (화)

`02_advance/`에 심화 예제 `07`~`19`를 추가했다. (수업 자료 보고 보충)

| 파일 | 내용 |
|---|---|
| `v05a_07_region.py` | 영역 안 객체 세기 |
| `v05a_08_mouse_region.py` | 클릭해서 영역 좌표 뽑기 |
| `v05a_09_inout.py` | 선을 기준으로 IN / OUT 세기 |
| `v05a_10~12_sahi_*.py` | SAHI: 사진을 잘라서 작은 물체 찾기 |
| `v05a_13_speed.py` | 차량 속도 추정 |
| `v05a_14_sam.py`, `v05a_15_fastsam.py` | SAM, FastSAM 세그멘테이션 |
| `v05a_16_openvino.py`, `v05a_17_fps.py` | OpenVINO 변환, FPS 비교 |
| `v05a_18_search.py` | 이미지 검색 웹앱 |
| `v05a_19_streamlit.py` | Streamlit 웹 화면 (`streamlit run`으로 실행) |

- SAHI 시험: 통째로 보면 10개, 200x200으로 잘라서 보면 28개를 찾았다.
- 속도 추정의 `meter_per_pixel`은 카메라마다 직접 재야 한다.

---

## 2026-12-14 (월)

### 오늘 한 것
사진 한 장에서 넘어가 **영상과 실시간 CCTV**를 다뤘다.

| 파일 | 내용 |
|---|---|
| `01_basic/v05b_07_save.py` | `save=True`로 결과 저장 |
| `01_basic/v05b_08_param.py` | `conf`, `max_det` 파라미터 |
| `01_basic/v05b_09_class.py` | `classes`로 원하는 객체만, `iou` |
| `01_basic/v05b_10_stream.py` | CCTV 스트림 추론 |
| `01_basic/v05b_11_puttext.py` | 사람, 자동차 수를 화면에 쓰기 |
| `02_advance/v05a_01_track.py` | 객체 추적 (ID 붙이기) |
| `02_advance/v05a_02_heatmap.py` | 히트맵 |
| `02_advance/v05a_03_alaram.py` | 자동차 2대 이상이면 메일 알람 |
| `02_advance/v05a_04_blur.py` | 얼굴 블러 |
| `02_advance/v05a_05_distance.py` | 클릭한 두 사람 사이 거리 |
| `02_advance/v05a_06_distance_status.py` | 거리에 따라 DANGER / WARNING / SAFE |

### 영상 읽기 흐름
```python
cap = cv2.VideoCapture(주소)      # 0이면 웹캠, 파일 경로, m3u8 주소도 된다
while cap.isOpened():
    success, frame = cap.read()   # 한 장씩 꺼내기
    if not success:
        break
    results = model(frame)
    cv2.imshow("YOLO", results[0].plot())
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
cap.release()
cv2.destroyAllWindows()
```

### 자주 쓴 것
- `conf`: 이 확신도보다 낮으면 버린다.
- `max_det`: 최대 탐지 개수.
- `classes=[0, 2]`: 원하는 클래스만 (0 사람, 2 자동차, 5 버스).
- `model.track(frame, persist=True)`: 같은 객체에 같은 ID를 붙인다.
- `cv2.putText`: 색은 BGR 순서, 한글은 깨진다.
- `cv2.WINDOW_NORMAL`: 창 크기를 조절할 수 있다. 세로 영상은 창도 세로로 잡아야 안 찌그러진다.

### 메모
- CCTV 주소는 브라우저 `F12` → Network → `m3u8` 검색으로 찾는다. 토큰이 붙은 주소는 시간이 지나면 만료된다.
- 메일 알람은 Gmail **앱 비밀번호**가 필요하다. `mail_config.py`에 따로 두고 저장소에는 올리지 않는다.
- 거리 값은 화면 픽셀 기준이라 실제 미터가 아니다.
- 블러는 탐지가 안 된 프레임에서는 얼굴이 그대로 보인다.

### 분류 미션
갤럭시 vs 아이폰 분류 모델을 만들었다. test 정확도 94.2%. 자세한 내용은 [제출 폴더](01_basic/make_cls_yolo_model/submission) 참고.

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
