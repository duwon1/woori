import pyfiglet
from termcolor import colored


def print_color_figlet(sentence: str, color: str) -> None:
    """
    입력된 문자열을 pyfiglet으로 바꾸고 색을 입혀 출력합니다.
    매개변수: sentence (str), color (str)
    반환: None
    """
    print(colored(pyfiglet.figlet_format(sentence), color))


print_color_figlet("GOOD", "red")
