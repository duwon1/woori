import pyfiglet


def add(a, b):
    return a + b


print(add(7, 3))

add_lambda = lambda a, b: a + b  # 함수명 = lambda 매개변수: 반환값
print(add_lambda(7, 3))

decorate_text = lambda text: pyfiglet.figlet_format(text)
print(decorate_text("Lambda"))
