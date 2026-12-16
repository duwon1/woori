# 10. OCR

Tesseract 엔진과 `pytesseract` 로 이미지 속 글자를 읽는 실습.

| 파일 | 내용 |
|---|---|
| `v10_02_ocr_img.py` | 이미지에서 영어 글자 읽기 |
| `v10_04_ocr_kor.py` | 한글 + 영어 읽기 |
| `image.png`, `image_kor.png` | 영어, 한글 실습 이미지 |

## 설치
1. Tesseract 엔진: https://github.com/UB-Mannheim/tesseract/wiki (설치할 때 Korean 언어 데이터 체크)
2. 라이브러리: `pip install pytesseract pillow`

## 참고
- 실행은 `woori` 폴더에서 한다.
- 해상도가 낮거나 특이한 글꼴은 인식률이 떨어진다. 흑백 변환, 크기 조정으로 개선할 수 있다.
