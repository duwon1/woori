# ITS 공개 API 요청 주소 만들기
from api_config import ITS_API_KEY  # 인증키: 정부 사이트에서 받은 "비밀번호"

#1 도로 유형 (its: 일반도로, ex: 고속도로)
road_type = "its"

#2 관심 영역 (경도, 위도 범위): 지도 위의 사각형 안에 있는 CCTV만 요청
minX, maxX = 120.95, 127.02  # 경도 (가로)
minY, maxY = 30.55, 37.69    # 위도 (세로)

#3 응답 형식
getType = "json"

#4 요청 주소 조립
url_cctv = (
    f"https://openapi.its.go.kr:9443/cctvInfo"
    f"?apiKey={ITS_API_KEY}&type={road_type}&cctvType=1"
    f"&minX={minX}&maxX={maxX}"
    f"&minY={minY}&maxY={maxY}&getType={getType}"
)

# 인증키는 화면에 그대로 보이지 않게 가려서 출력
print(url_cctv.replace(ITS_API_KEY, "****"))
