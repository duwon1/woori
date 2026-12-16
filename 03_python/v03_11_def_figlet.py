import pyfiglet


def print_figlet(sentence: str) -> None:
    """
    입력된 문자열을 pyfiglet 형식으로 출력합니다.
    매개변수: sentence (str)
    반환: None
    """
    print(pyfiglet.figlet_format(sentence))


print_figlet("GOOD")
