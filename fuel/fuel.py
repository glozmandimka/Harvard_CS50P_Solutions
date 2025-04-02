def main():
    while True:
        prompt = convert(input("Fraction: "))
        if prompt:
            break
    print(gauge(prompt))


def gauge(a: int) -> str:
    if a <= 1 or a == 101:
        return "E"
    elif 1 < a < 99:
        return f"{a}%"
    else:
        return "F"


def convert(s: str) -> int:
    try:
        a, b = s.split("/")
        c = int(a) / int(b)
        if c > 1:
            return 0
        if int(a) == 0:
            return 101
        return round(c * 100)
    except ValueError:
        return 0
    except ZeroDivisionError:
        return 0


main()
