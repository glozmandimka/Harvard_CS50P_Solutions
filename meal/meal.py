def main():
    text = input("What time is it? ")
    time = convert(text)
    if 7 <= time <= 8:
        print("breakfast time")
    elif 12 <= time <= 13:
        print("lunch time")
    elif 18 <= time <= 19:
        print("dinner time")


def convert(time: str) -> float:
    if len(time) == 4 or len(time) == 5:
        time = time.split(":")
        n = (float(time[0]) * 60 + float(time[1])) / 60
        return n
    # Для поддержки формата времени (#:## a.m.) и (##:## a.m.)  (#:## p.m.) и (##:## p.m.)
    if len(time) == 9 or len(time) == 10:
        if 'p.m.' in time and time[:2] != '12':
            time = time[:-5]
            time = time.split(":")
            n = (float(time[0]) * 60 + float(time[1])) / 60 + 12
            return n
        else:
            time = time[:-5]
            time = time.split(":")
            n = (float(time[0]) * 60 + float(time[1])) / 60
            return n


if __name__ == "__main__":
    main()
