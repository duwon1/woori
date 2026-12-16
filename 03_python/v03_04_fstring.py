name = "King"
age = 99

print("저는", name, "입니다. 나이는", age, "살입니다.")   # 기존 방식
print(f"저는 {name}입니다. 나이는 {age}살입니다.")        # f-string
print(f"{5} + {3} = {5 + 3}")
print(f"소수점 2자리: {3.14159:.2f}")
print("저는 {}입니다. 나이는 {}살입니다.".format(name, age))  # format 방식
