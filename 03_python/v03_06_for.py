mixed = [1, "hello", 3.14, True]

for item in mixed:
    print(item)

for index, item in enumerate(mixed):  # 번호와 값을 함께
    print(f"index: {index}, item: {item}")
