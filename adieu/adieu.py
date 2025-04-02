from inflect import engine


def main():
    names = list()
    while True:
        try:
            names.append(input("Name: "))
        except EOFError:
            break
    text = f"Adieu, adieu, to {compiler(names)}"
    print(text)


def compiler(names: list) -> str:
    text = engine()
    return text.join(words=names)


main()
