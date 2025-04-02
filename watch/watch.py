import re


def main():
    print(parse(input("HTML: ")))


def parse(html: str) -> str:
    if match := re.search(r"<iframe src=\"https?://(?:www\.)?youtube\.com/embed/([^\"]+)(</iframe>)?", html):
        return f"https://youtu.be/{match.group(1)}"
    else:
        return "None"


if __name__ == "__main__":
    main()

