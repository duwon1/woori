# 변수 타입 9가지
age = 25                                  # int: 정수
temperature = 36.5                        # float: 실수
name = "홍길동"                           # str: 문자열
is_student = True                         # bool: 참/거짓
fruits = ["사과", "바나나", "포도"]       # list: 순서 있음, 수정 가능
location = (37.56, 126.97)                # tuple: 순서 있음, 수정 불가
student = {"name": "홍길동", "age": 25}   # dict: 키-값
lotto = {3, 12, 25, 33, 41, 45}           # set: 중복 없음, 순서 없음
phone = None                              # NoneType: 값 없음

print(type(age))
print(isinstance(age, int))

# 이름 규칙: 영문, 숫자, _ 사용 / 숫자로 시작 불가 / 대소문자 구분 / 예약어 불가
user_name = "Alice"    # snake_case: 변수, 함수 (권장)


class UserProfile:     # PascalCase: 클래스
    pass
