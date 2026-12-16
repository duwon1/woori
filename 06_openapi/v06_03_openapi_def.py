# CCTV 주소 가져오는 코드를 함수로 정리하기
import json
import urllib.request

import pandas as pd

from api_config import ITS_API_KEY


def its_cctv(cctv_index: int = 77) -> str:
    """ITS 공개 API에서 CCTV 목록을 받아 지정한 번호의 영상 주소를 돌려준다.

    Args:
        cctv_index: CCTV 목록에서 꺼낼 번호 (0부터). 기본값 77.

    Returns:
        선택한 CCTV의 영상 주소 (m3u8 문자열).
    """
    road_type, getType = "its", "json"
    minX, maxX, minY, maxY = 120.95, 127.02, 30.55, 37.69
    url_cctv = (
        f"https://openapi.its.go.kr:9443/cctvInfo"
        f"?apiKey={ITS_API_KEY}&type={road_type}&cctvType=1"
        f"&minX={minX}&maxX={maxX}"
        f"&minY={minY}&maxY={maxY}&getType={getType}"
    )

    response = urllib.request.urlopen(url_cctv)
    json_object = json.loads(response.read().decode("utf-8"))
    cctv_play = pd.json_normalize(json_object["response"]["data"])

    test_url = cctv_play["cctvurl"][cctv_index]
    print(f"선택된 CCTV URL : {test_url},  CCTV 번호 : {cctv_index}")
    return test_url


# 이 파일을 직접 실행할 때만 동작 (다른 파일에서 import 하면 실행 안 됨)
if __name__ == "__main__":
    its_cctv(50)
