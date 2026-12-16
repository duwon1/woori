# 06. OpenAPI

공공 API(국토교통부 ITS)로 전국 도로 CCTV 영상 주소를 가져왔다.

---

## 2026-12-15 (화)

| 파일 | 내용 |
|---|---|
| `v06_01_openapi.py` | 인증키, 도로 유형, 경도/위도 범위로 요청 주소 만들기 |
| `v06_02_openapi_stream.py` | API를 호출해서 CCTV 목록과 영상 주소 가져오기 |
| `v06_03_openapi_def.py` | 위 코드를 `its_cctv()` 함수로 정리 |

### 흐름
`urlopen` (응답) → `read().decode()` (글자) → `json.loads` (사전) → `json_normalize` (표)

### 요청 값
| 이름 | 뜻 |
|---|---|
| `apiKey` | 발급받은 인증키 |
| `type` | `its` 일반도로, `ex` 고속도로 |
| `cctvType` | `1`은 실시간 스트리밍 |
| `minX`, `maxX` | 경도 범위 |
| `minY`, `maxY` | 위도 범위 |
| `getType` | 응답 형식 (`json`) |

### 메모
- 인증키는 같은 폴더의 `api_config.py`에 `ITS_API_KEY = "키"` 형식으로 둔다. 저장소에는 올리지 않는다.
- `pandas`가 필요하다. `pip install pandas`
- CCTV 번호와 개수는 조회할 때마다 달라질 수 있다.

## 그 밖의 API
| 파일 | 내용 | `api_config.py`에 넣을 이름 |
|---|---|---|
| `v06_04_openapi_yolo.py` | CCTV 영상에 YOLO 연결 | (ITS 키) |
| `v06_05_aladin.py` | 알라딘 베스트셀러 | `ALADIN_KEY` |
| `v06_06_weather.py` | 기상청 단기예보 | `DATA_GO_KR_KEY` |
| `v06_07_kakao.py` | 카카오 장소 검색 | `KAKAO_KEY` |
| `v06_08_naver.py` | 네이버 뉴스 검색 | `NAVER_CLIENT_ID`, `NAVER_CLIENT_SECRET` |
| `v06_09_tmap.py` | Tmap 장소 검색 | `TMAP_KEY` |
