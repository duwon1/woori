from transformers import pipeline
from deep_translator import MyMemoryTranslator  # 무료 번역, 키 불필요 (IP당 하루 5,000자)


def trans_en_to_ko(sentence):
    """주어진 영어 문장을 한국어로 번역하는 함수"""
    return MyMemoryTranslator(source="en-US", target="ko-KR").translate(sentence)


summarizer = pipeline("summarization", model="t5-small")

text = """
A special 25th anniversary edition of the extraordinary international bestseller, including a new Foreword by Paulo Coelho.
Combining magic, mysticism, wisdom and wonder into an inspiring tale of self-discovery, The Alchemist has become a modern classic, selling millions of copies around the world and transforming the lives of countless readers across generations.
Paulo Coelho's masterpiece tells the mystical story of Santiago, an Andalusian shepherd boy who yearns to travel in search of a worldly treasure. His quest will lead him to riches far different-and far more satisfying-than he ever imagined.
"""

sum_text = summarizer(text)[0]["summary_text"]
print(f"### 요약된 영어 문장 : {sum_text} ###")

print(f"### 번역된 한국어 문장 : {trans_en_to_ko(sum_text)} ###")
