from emoji import emojize


def main():
    prompt = input("Input: ")
    print(f"Output: {convert_emojize(prompt)}")


def convert_emojize(s: str) -> str:
    return emojize(s, language='alias')


main()
