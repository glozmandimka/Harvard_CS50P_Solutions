def convert(text: str) -> str:
    text = text.replace(":)", "🙂")
    return text.replace(":(", "🙁")


def main():
    message = input()
    print(convert(message))


main()
