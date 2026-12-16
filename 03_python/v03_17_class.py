# 클래스: 정보(속성)와 행동(메서드)을 한 묶음으로
class Bbang:
    def __init__(self, flavor, price):  # 객체를 만들 때 자동 실행
        self.flavor = flavor
        self.price = price

    def introduce(self):
        print(f"저는 {self.flavor} 붕어빵, {self.price}원이에요!")


red_bean = Bbang("팥", 1000)
cream = Bbang("슈크림", 1500)

red_bean.introduce()
cream.introduce()
print(cream.price)
