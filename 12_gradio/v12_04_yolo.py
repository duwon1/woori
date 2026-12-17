import gradio as gr
from ultralytics import YOLO

# 1. 모델 로드 (파일이 없으면 자동 다운로드)
model = YOLO("yolo11n.pt")


# 2. 이미지 탐지 함수
def det_image(image):
    # Gradio 는 RGB, YOLO 는 numpy 입력을 BGR 로 보기 때문에 순서를 뒤집어 줌
    results = model(image[..., ::-1])
    annotated = results[0].plot()  # 결과 그림은 BGR
    return annotated[..., ::-1]    # 다시 RGB 로


# 3. 웹 화면 생성 + 실행
gr.Interface(
    fn=det_image,
    inputs=gr.Image(type="numpy"),
    outputs=gr.Image(),
    title="YOLO 이미지 객체 탐지",
    description="이미지를 업로드하면 YOLO가 객체를 탐지합니다.",
).launch()
