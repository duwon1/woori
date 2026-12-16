import pyfiglet
from termcolor import colored

print(colored(pyfiglet.figlet_format("Hello"), "red"))
print(colored(pyfiglet.figlet_format("Python"), "yellow", "on_blue", ["bold"]))
