def meters_to_feet(meters):
    return meters * 3.28084


# 올바른 값을 넣을 때까지 반복
while True:
    user_input = input("미터 값을 입력해주세요: ")
    try:
        meters = float(user_input)
        print(f"{meters}m는 {meters_to_feet(meters):.2f}ft입니다.")
        break  # 성공하면 탈출
    except ValueError:
        print("숫자를 입력해주세요. 다시 시도하세요.")

# 카운트다운
number = 5
while number > 0:
    print(number)
    number -= 1
print("발사!")
