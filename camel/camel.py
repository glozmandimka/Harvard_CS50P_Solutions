def main():
    text = input("camelCase: ")
    print(f'snake_case: {convert(text)}')


def convert(s: str) -> str:
    for i in range(len(s)):
        if s[i].isalpha() and s[i].isupper():
            s = s[:i] + f'_{s[i].lower()}' + s[i + 1:]
    return s


main()
