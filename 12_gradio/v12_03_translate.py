import gradio as gr
# 수업 코드는 GoogleTranslator 인데 요청이 차단되면(TooManyRequests) MyMemory 를 사용
from deep_translator import MyMemoryTranslator


# 1. 번역 함수 (영어 -> 한국어)
def trans_en_to_ko(text):
    return MyMemoryTranslator(source="en-US", target="ko-KR").translate(text)


# 2. 웹 화면 생성 + 실행
gr.Interface(
    fn=trans_en_to_ko,
    inputs="text",
    outputs="text",
    title="Simple Translation Website",
    description="영어 문장을 입력하면 한국어로 번역됩니다.",
).launch()
