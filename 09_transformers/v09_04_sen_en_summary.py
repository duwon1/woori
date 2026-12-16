from transformers import pipeline

# T5: 긴 영어 글을 짧게 요약
summarizer = pipeline("summarization", model="t5-small")

text = """
A special 25th anniversary edition of the extraordinary international bestseller, including a new Foreword by Paulo Coelho.
Combining magic, mysticism, wisdom and wonder into an inspiring tale of self-discovery, The Alchemist has become a modern classic, selling millions of copies around the world and transforming the lives of countless readers across generations.
Paulo Coelho's masterpiece tells the mystical story of Santiago, an Andalusian shepherd boy who yearns to travel in search of a worldly treasure. His quest will lead him to riches far different-and far more satisfying-than he ever imagined.
"""

summary = summarizer(
    text,
    min_length=50,    # 최소 토큰 수
    max_length=100,    # 최대 토큰 수
    do_sample=False,  # 매번 같은 결과
)

print(f"요약된 문장 : {summary[0]['summary_text']}")
