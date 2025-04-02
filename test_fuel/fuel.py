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
    a, b = s.split("/")
    if int(b) == 0:
        raise ZeroDivisionError
    c = int(a) / int(b)
    if c > 1:
        raise ValueError
    return round(c * 100)



if __name__ == "__main__":
    main()
