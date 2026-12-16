# ITS API를 불러서 CCTV 영상 주소 가져오기
import json             # JSON 글자를 사전(dict)으로 바꾸기
import urllib.request   # 인터넷 주소로 자료 요청하기

import pandas as pd     # 표(DataFrame)로 다루기

from api_config import ITS_API_KEY

road_type = "its"
minX, maxX = 120.95, 127.02
minY, maxY = 30.55, 37.69
getType = "json"

url_cctv = (
    f"https://openapi.its.go.kr:9443/cctvInfo"
    f"?apiKey={ITS_API_KEY}&type={road_type}&cctvType=1"
    f"&minX={minX}&maxX={maxX}"
    f"&minY={minY}&maxY={maxY}&getType={getType}"
)

#1 요청 보내고 응답 받기
response = urllib.request.urlopen(url_cctv)

#2 bytes -> str -> dict
json_str = response.read().decode("utf-8")
json_object = json.loads(json_str)

#3 CCTV 목록만 꺼내서 표로 만들기
cctv_play = pd.json_normalize(json_object["response"]["data"])
print(f"CCTV 개수: {len(cctv_play)}")

#4 77번 CCTV의 이름과 영상 주소 출력
print(f"선택된 CCTV 이름: {cctv_play['cctvname'][77]}")
test_url = cctv_play["cctvurl"][77]
print(f"선택된 CCTV URL : {test_url}")
