import pytesseract
from PIL import Image

# 1. Tesseract 실행 파일 경로 지정
pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"

# 2. 이미지 불러오기 (woori 폴더에서 실행)
image = Image.open("10_ocr/image.png")

# 3. OCR 수행
results = pytesseract.image_to_string(image, lang="eng")

# 4. 결과 출력
print(results.strip())
