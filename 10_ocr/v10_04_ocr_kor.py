import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"

# 한글이 적힌 이미지
image = Image.open("10_ocr/image_kor.png")

# 전처리: 흑백으로 바꾸고 0.75배로 줄임 (이 이미지에서 인식률이 가장 높았음)
image = image.convert("L")
image = image.resize((int(image.width * 0.75), int(image.height * 0.75)), Image.LANCZOS)

# 한글 + 영어 동시 인식
# --psm 6: 이미지를 하나의 글 덩어리로 보고 읽음 (기본값은 일부 줄을 잘못 읽었음)
results = pytesseract.image_to_string(image, lang="kor+eng", config="--psm 6")

print(results.strip())
