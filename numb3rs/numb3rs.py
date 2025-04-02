import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip: str) -> bool:
    if not (ans := re.search(r"^(\d+)\.(\d+)\.(\d+)\.(\d+)$", ip)):
        return False
    for dig in range(1, 5):
        if int(ans.group(dig)) > 255 or int(ans.group(dig)) < 0:
            return False
    return True


if __name__ == "__main__":
    main()
