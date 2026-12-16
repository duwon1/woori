# 리스트: 순서 있음, 수정 가능, 중복 허용
colors = ["red", "green", "blue"]
print(colors[0])    # 첫 번째
print(colors[-1])   # 마지막
print(colors[0:2])  # 슬라이싱

colors[-1] = "black"
colors.append("pink")      # 끝에 추가
colors.insert(0, "white")  # 위치 지정 삽입
colors.remove("white")     # 값으로 제거
print(colors)

numbers = [8, 5, 3, 2, 7]
numbers.sort()
numbers.sort(reverse=True)
numbers.reverse()
print(numbers, 2 in numbers)
