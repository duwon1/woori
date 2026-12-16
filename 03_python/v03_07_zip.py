names = ["뽀삐", "초코", "쿠키"]
scores = [95, 88, 72]

for name, score in zip(names, scores):
    print(f"{name}: {score}점")

print(list(zip(names, scores)))

keys = ["이름", "나이", "직업"]
values = ["홍길동", 30, "개발자"]
print(dict(zip(keys, values)))

# 길이가 다르면 짧은 쪽에 맞춰 끝난다
