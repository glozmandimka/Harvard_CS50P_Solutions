import re


def main():
    print(convert(input("Hours: ")))


def convert(time: str) -> str:
    if match := re.search(
            r"^(?P<start_hour>\d\d?):?(?P<start_minute>\d\d)? (?P<start_m>AM|PM) to (?P<finish_hour>\d\d?):?(?P<finish_minute>\d\d)? (?P<finish_m>AM|PM)$",
            time):
        start_hour = match.group("start_hour")
        if match.group("start_minute"):
            start_minute = match.group("start_minute")
        else:
            start_minute = "00"
        start_m = match.group("start_m")
        finish_hour = match.group("finish_hour")
        if match.group("finish_minute"):
            finish_minute = match.group("finish_minute")
        else:
            finish_minute = "00"
        finish_m = match.group("finish_m")
        if (1 <= int(start_hour) <= 12) and (1 <= int(finish_hour) <= 12) and (0 <= int(start_minute) < 60) and (
                0 <= int(finish_minute) < 60):
            start_hour = convert_time(start_hour, start_m)
            finish_hour = convert_time(finish_hour, finish_m)
            return f"{start_hour:02}:{start_minute:02} to {finish_hour:02}:{finish_minute:02}"
        else:
            raise ValueError
    else:
        raise ValueError


def convert_time(hour: str, am_or_pm: str) -> int:
    if am_or_pm == "AM":
        if hour == "12":
            return 0
        else:
            return int(hour)
    else:
        if hour == "12":
            return int(hour)
        else:
            return int(hour) + 12


if __name__ == "__main__":
    main()
