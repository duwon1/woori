# 설정: 같은 폴더의 api_config.py 에 NAVER_CLIENT_ID, NAVER_CLIENT_SECRET = "발급받은 키" 를 추가

# 네이버 검색 API: 뉴스 (book / shop / blog 로 바꾸면 다른 검색)
import requests

import api_config

headers = {
    "X-Naver-Client-Id": getattr(api_config, "NAVER_CLIENT_ID", ""),
    "X-Naver-Client-Secret": getattr(api_config, "NAVER_CLIENT_SECRET", ""),
}
params = {"query": "인공지능", "display": 5, "sort": "date"}
url = "https://openapi.naver.com/v1/search/news.json"
data = requests.get(url, headers=headers, params=params, timeout=10).json()

for item in data.get("items", []):
    print(item["title"], "|", item["pubDate"])
if "items" not in data:
    print("조회 실패 (키를 확인하세요):", data.get("errorMessage"))
