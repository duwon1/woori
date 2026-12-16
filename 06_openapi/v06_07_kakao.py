# 설정: 같은 폴더의 api_config.py 에 KAKAO_KEY = "발급받은 키" 를 추가

# 카카오 로컬 API: 장소 검색
import requests

import api_config

headers = {"Authorization": f"KakaoAK {getattr(api_config, 'KAKAO_KEY', '')}"}
params = {"query": "강남역 카페", "size": 5}
url = "https://dapi.kakao.com/v2/local/search/keyword.json"
data = requests.get(url, headers=headers, params=params, timeout=10).json()

for p in data.get("documents", []):
    print(p["place_name"], "|", p["address_name"])
if "documents" not in data:
    print("조회 실패 (키를 확인하세요):", data.get("message"))
