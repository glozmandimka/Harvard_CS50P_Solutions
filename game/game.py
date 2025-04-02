from random import randint
from sys import exit

def main():
    while True:
        try:
            level = int(input("Level: "))
            if level <= 0:
                raise ValueError
            break
        except ValueError:
            pass
    target = randint(1, level)
    prompt = -1
    while target != prompt:
        try:
            prompt = int(input("Guess: "))
        except ValueError:
            continue
        if prompt > target:
            print("Too large!")
        elif prompt < target:
            print("Too small!")
    sys.exit("Just right!")



main()
