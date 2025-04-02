def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def check_digit(s: str) -> bool:
    for i in range(2, len(s) - 1):
        if s[i].isdigit():
            if s[i + 1].isalpha():
                return False
        if s[i] == "0":
            return False
    return True


def is_valid(s):
    if len(s) < 2 or len(s) > 6:
        return False
    if not s[0].isalpha() or not s[1].isalpha():
        return False
    if not check_digit(s):
        return False
    for alfa in ['.', ' ', ',']:
        if alfa in s:
            return False
    return True


if __name__ == "__main__":
    main()
