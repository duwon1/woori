import pyfiglet
from termcolor import colored


# print는 보여주기만 하고, return은 결과를 돌려줘서 다시 쓸 수 있다
def color_figlet(sentence: str, color: str) -> str:
    """
    입력된 문자열을 pyfiglet으로 바꾸고 색을 입혀 돌려줍니다.
    매개변수: sentence (str), color (str)
    반환: str
    """
    return colored(pyfiglet.figlet_format(sentence), color)


color_figlet("GOOD", "red")          # 아무것도 출력되지 않음
print(color_figlet("GOOD", "red"))   # print로 감싸야 출력
