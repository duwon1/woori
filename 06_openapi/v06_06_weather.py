# 설정: 같은 폴더의 api_config.py 에 DATA_GO_KR_KEY = "발급받은 키" 를 추가

# 기상청 단기예보 API (data.go.kr)
from datetime import datetime

import requests

import api_config

params = {
    "serviceKey": getattr(api_config, "DATA_GO_KR_KEY", ""),
    "numOfRows": 10,
    "pageNo": 1,
    "dataType": "JSON",
    "base_date": datetime.now().strftime("%Y%m%d"),
    "base_time": "0500",  # 예보 기준 시각 (05시 이후에 조회)
    "nx": 60,             # 서울 격자 X
    "ny": 127,            # 서울 격자 Y
}
url = "https://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getVilageFcst"
res = requests.get(url, params=params, timeout=10)

try:
    for item in res.json()["response"]["body"]["items"]["item"][:5]:
        print(item["category"], item["fcstValue"])
except (ValueError, KeyError):
    print("조회 실패 (키와 기준 시각을 확인하세요). 상태 코드:", res.status_code)
