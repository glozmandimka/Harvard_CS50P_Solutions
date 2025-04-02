from sys import exit, argv


def main():
    counter = 0
    if is_valid_launch():
        with open(argv[1]) as file:
            for line in file:
                if is_string(line):
                    counter += 1
    print(counter)


def is_string(s: str) -> bool:
    s = s.strip()
    if s == '' or s.startswith("#"):
        return False
    return True


def is_valid_launch() -> bool:
    if len(argv) < 2:
        exit("Too few command-line arguments")
    elif len(argv) > 2:
        exit("Too many command-line arguments")
    if argv[1][-3:] != '.py':
        exit("Not a Python file")
    try:
        open(f"{argv[1]}")
    except FileNotFoundError:
        exit("File does not exist")
    return True


if __name__ == "__main__":
    main()
