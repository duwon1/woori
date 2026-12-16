# 08. Hugging Face

`InferenceClient` 로 허깅페이스의 모델을 API 로 호출하는 실습.

| 파일 | 내용 | 모델 |
|---|---|---|
| `v08_01_client.py` | 클라이언트 만들기 | - |
| `v08_02_llm.py` | LLM 채팅 | deepseek-ai/DeepSeek-V3.2 |
| `v08_03_tti.py` | 글로 이미지 생성 | black-forest-labs/FLUX.1-dev |

## 설치
```bash
pip install huggingface_hub python-dotenv Pillow
```

## 설정
[huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) 에서 토큰을 만들어 `woori/.env` 에 적는다. `.env` 는 GitHub 에 올리지 않는다.
```
HF_TOKEN=hf_본인토큰
```

## 참고
- 실행은 `woori` 폴더에서 한다.
- `provider` 는 모델을 실제로 돌려주는 서버 회사다. 모델마다 지원하는 곳이 다르다.
- 무료 사용량을 넘으면 `402 Payment Required` 가 나온다.
