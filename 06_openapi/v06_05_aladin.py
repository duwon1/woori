# 설정: 같은 폴더의 api_config.py 에 ALADIN_KEY = "발급받은 키" 를 추가

# 알라딘 도서 API: 베스트셀러 조회
import requests

import api_config

params = {
    "ttbkey": getattr(api_config, "ALADIN_KEY", ""),
    "QueryType": "Bestseller",  # Bestseller / NewAll / NewSpecial
    "MaxResults": 10,
    "SearchTarget": "Book",
    "output": "js",
    "Version": "20131101",
}
res = requests.get("https://www.aladin.co.kr/ttb/api/ItemList.aspx", params=params, timeout=10)
data = res.json()

for item in data.get("item", []):
    print(item["title"], "|", item["author"])
if "item" not in data:
    print("조회 실패 (키를 확인하세요):", data.get("errorMessage"))
