from sys import exit, argv
import random
from pyfiglet import Figlet


def main():
    figlet = Figlet()
    list_of_style = figlet.getFonts()
    if len(argv) == 1:
        index = random.randint(0, len(list_of_style))
        figlet.setFont(font=list_of_style[index])
    elif len(argv) == 3:
        if (argv[1] == '-f' or argv[1] == "--font") and (argv[2] in list_of_style):
            figlet.setFont(font=argv[2])
        else:
            exit("Invalid usage")
    else:
        exit("Invalid usage")
    print(figlet.renderText(input("Input: ")))


main()
