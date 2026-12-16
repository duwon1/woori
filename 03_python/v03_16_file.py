# with: 블록이 끝나면 파일을 자동으로 닫아준다
path = "03_python/memo.txt"

with open(path, "w", encoding="utf-8") as f:  # 새로 쓰기 (덮어씀)
    f.write("안녕, 파이썬!\n")
    f.write("with문이 자동으로 닫아줌\n")

with open(path, "a", encoding="utf-8") as f:  # 이어 쓰기
    f.write("새로운 한 줄 추가\n")

with open(path, "r", encoding="utf-8") as f:  # 읽기
    print(f.read())
