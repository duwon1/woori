from sentence_transformers import SentenceTransformer, util

# 사전 학습된 임베딩 모델 불러오기 (처음 한 번만 다운로드)
# all-MiniLM-L6-v2: 영어 문장을 384개의 숫자(벡터)로 바꿔주는 가벼운 모델
model = SentenceTransformer("all-MiniLM-L6-v2")

# 비교할 두 문장 (어순만 다르고 의미가 같음 -> 높은 유사도)
sen1 = "He is reading a book in the library"
sen2 = "He is at the library reading a book"

# 의미가 다른 예시로 바꿔보면 낮게 나옴
# sen1 = "The cat is sleeping on the sofa"
# sen2 = "Tomorrow, I have a math exam at school"

# 문장 -> 숫자 벡터(임베딩)
emb1 = model.encode(sen1, convert_to_tensor=True)
emb2 = model.encode(sen2, convert_to_tensor=True)

# 코사인 유사도: 두 벡터의 방향이 비슷할수록 1, 관련 없으면 0, 반대면 -1
cos_sim = util.pytorch_cos_sim(emb1, emb2)

print(f"두 문장의 유사도 : {cos_sim.item():.4f}")
