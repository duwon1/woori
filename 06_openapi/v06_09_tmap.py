# 설정: 같은 폴더의 api_config.py 에 TMAP_KEY = "발급받은 키" 를 추가

# Tmap API: 장소 검색 (자동차 경로는 POST /tmap/routes)
import requests

import api_config

headers = {"appKey": getattr(api_config, "TMAP_KEY", "")}
params = {"version": 1, "searchKeyword": "부천역", "count": 5}
res = requests.get("https://apis.openapi.sk.com/tmap/pois", headers=headers, params=params, timeout=10)

try:
    for p in res.json()["searchPoiInfo"]["pois"]["poi"]:
        print(p["name"], "|", p["noorLat"], p["noorLon"])
except (ValueError, KeyError):
    print("조회 실패 (키를 확인하세요). 상태 코드:", res.status_code)
