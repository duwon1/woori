# 04. 데이터 수집과 증강

웹캠으로 사진을 찍는 것부터 시작해서, 일정에 맞춰 자동으로 수집하고, 모은 이미지를 증강하는 것까지 해봤다.

---

## 2026-12-09 (수)

### 오늘 한 것
코드를 한 단계씩 발전시키는 흐름이었다.

| 파일 | 내용 |
|---|---|
| `v04_03_cv2_capture.py` | 웹캠으로 사진 한 장 찍어서 저장 |
| `v04_04_cv2_capture_def.py` | 위 코드를 함수(`capture_images`)로 묶기 |
| `v04_05_schdule.py` | `schedule`로 5초마다 자동 촬영 |
| `v04_05_schdule_lab.py` | 요일과 시간대를 정해서 촬영 (고객사별 수집 일정) |
| `v04_06_augmentation.py` | 이미지 증강 6종을 한 화면에 비교 |

### 1. 웹캠으로 사진 찍기
```python
cap = cv2.VideoCapture(0)       # 카메라 ON (0번 카메라)
success, frame = cap.read()     # success: 성공 여부, frame: 찍힌 이미지
cv2.imwrite(file_path, frame)   # 파일로 저장
cap.release()                   # 카메라 종료
```
- 파일 이름에 찍은 시간(`result_20261209_103022.jpg`)을 넣으면 여러 장을 찍어도 이름이 안 겹친다.
- 저장 폴더는 `os.makedirs(save_dir, exist_ok=True)`로 없을 때만 만든다.
- `success`가 `False`면 카메라를 못 찾은 것이니 저장하지 않고 메시지만 띄운다.

### 2. 스케줄러로 자동 수집
```python
schedule.every(5).seconds.do(capture_images)

while True:
    schedule.run_pending()   # 예약된 작업 실행
    time.sleep(1)            # 1초 대기
```
- 예약만 걸어두면 안 돌아가고, `while True`에서 `run_pending()`을 계속 불러줘야 한다.

### 3. 요일, 시간대 지정 (고객사별 일정)
상황: 고객사마다 데이터를 수집하는 요일과 시간이 다르다.

```python
def job(days, start, end):
    now = datetime.now()
    current = now.strftime("%H:%M")
    if now.weekday() in days:            # 원하는 요일
        if start <= current <= end:      # 원하는 시간
            capture_images()

# 월=0 ... 일=6
schedule.every(1).minutes.do(job, [0, 2, 4], "09:30", "18:15")  # A사: 월수금
schedule.every(1).minutes.do(job, [1, 3], "13:00", "17:45")     # B사: 화목
```
- 1분마다 `job`을 부르고, 안에서 요일과 시간을 검사해서 조건이 맞을 때만 촬영한다.
- `"09:30" <= "10:05"`처럼 `HH:MM` 문자열은 그대로 크기 비교가 된다. 시간이 항상 두 자리라서 가능한 방법이다.

### 4. 이미지 증강
Pillow로 한 장의 이미지를 여러 모양으로 만들어 학습 데이터를 늘리는 방법을 해봤다.

| 증강 | 코드 |
|---|---|
| 회전 | `img.rotate(90)` |
| 밝기 | `ImageEnhance.Brightness(img).enhance(0.5)` |
| 좌우 반전 | `ImageOps.mirror(img)` |
| 상하 반전 | `ImageOps.flip(img)` |
| 흑백 | `ImageOps.grayscale(img)` |

- 불러온 뒤 `convert("RGB")`를 하는 이유: PNG 같은 이미지는 투명 채널(A)이 있어서, 3채널로 맞춰주려고.
- `matplotlib`의 `subplots(2, 3)`으로 원본과 증강 결과를 한 화면에 나란히 띄웠다.

### 5. 라벨 파일
`captured_images/`에는 증강 이미지(`img_flip.jpg` 등)와 같은 이름의 `.txt` 파일이 같이 있다.
- `classes.txt`: 클래스 이름 목록 (`person`)
- 각 이미지의 `.txt`: `클래스번호 중심x 중심y 너비 높이` 형식. 값은 이미지 크기에 대한 0~1 비율이다. 이게 YOLO 학습용 라벨 형식이다.
- 이미지를 뒤집거나 돌리면 박스 위치도 같이 바뀌어야 해서, 증강할 때 라벨도 함께 신경 써야 한다.

### 알게 된 점, 고쳐볼 것
- `v04_04_cv2_capture_def.py`에서 처음엔 사진이 찍혀도 항상 "실패"가 출력됐다. `capture_images()`에 `return`이 없어서 `None`이 반환되고, `if capture_images():`가 항상 거짓이 됐기 때문이다. `result = True`로 시작해서 카메라를 못 찾으면 `False`로 바꾸고 마지막에 `return result`를 하도록 고쳤다.
- 스케줄러 코드는 `while True`라서 멈추려면 터미널에서 `Ctrl+C`를 눌러야 한다.
- `v04_06_augmentation.py`의 이미지 경로가 특정 파일명(`pexels-...jpg`)으로 고정돼 있다. 파일이 없으면 `FileNotFoundError`가 난다.

---

## 보충: 데이터 수집처와 라벨링

### 공개 데이터
AIhub, CrowdHuman, 서울 열린데이터광장, 공공데이터포털, Kaggle, Hugging Face, Roboflow Universe, COCO, Open Images, ImageNet, Pexels, EarthCam

### 라벨링
- 도구: LabelImg(개발 종료), Roboflow(웹), Label Studio(로컬/웹)
- `v04_07_labeling.py`: YOLO-World로 자동 라벨링하고 `classes.txt` 만들기
- 학습할 때는 `classes.txt` 대신 `data.yaml`의 `names`를 쓴다.
