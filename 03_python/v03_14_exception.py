# 오류 날 수 있는 코드는 try, 오류가 나면 할 일은 except
user_input = input("미터 값을 입력해주세요: ")
try:
    meters = float(user_input)
except ValueError:
    print("숫자를 입력해주세요.")
else:       # 오류가 없을 때만
    print(f"{meters}m는 {meters * 3.28084:.2f}ft입니다.")
finally:    # 항상 실행
    print("끝")

try:
    result = 10 / 0
except ZeroDivisionError:
    print("0으로 나눌 수 없어요!")

try:
    result = "나이: " + 20
except TypeError as e:
    print("문자열과 숫자는 바로 합칠 수 없어요:", e)
