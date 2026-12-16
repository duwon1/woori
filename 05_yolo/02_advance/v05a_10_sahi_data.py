# SAHI 실습용 이미지 내려받기 (설치: pip install sahi)
from sahi.utils.file import download_from_url

base = "https://raw.githubusercontent.com/obss/sahi/main/demo/demo_data/"
save_dir = "05_yolo/02_advance/demo_data/"

# 멀리서 찍은 작은 차량 이미지
download_from_url(base + "small-vehicles1.jpeg", save_dir + "small-vehicles1.jpeg")
# 항공 촬영 지형 이미지
download_from_url(base + "terrain2.png", save_dir + "terrain2.png")

print("다운로드 완료")
