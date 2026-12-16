from sentence_transformers import SentenceTransformer, util

# 한국어 문장 임베딩 모델 (영어 버전에서 모델명과 문장만 교체)
model = SentenceTransformer("jhgan/ko-sroberta-multitask")

sen1 = "그는 도서관에서 책을 읽고 있다"
sen2 = "그는 책을 읽으며 도서관에 있다"

# 의미가 다른 예시
# sen1 = "고양이가 소파에서 자고 있다"
# sen2 = "내일은 학교에서 수학 시험이 있다"

emb1 = model.encode(sen1, convert_to_tensor=True)
emb2 = model.encode(sen2, convert_to_tensor=True)

cos_sim = util.pytorch_cos_sim(emb1, emb2)
print(f"두 문장의 유사도 : {cos_sim.item():.4f}")
