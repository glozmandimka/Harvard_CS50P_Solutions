def main():
    text = input("Input: ")
    print(f"Output: {shorten(text)}")


def shorten(s: str) -> str:
    for i in s:
        if i.upper() in ['A', 'E', 'I', 'O', 'U']:
            s = s.replace(i, '')
    return s


if __name__ == "__main__":
    main()
