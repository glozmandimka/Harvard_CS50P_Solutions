months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]


def is_valid(s: str) -> int:
    """
    Если возвращает 0, то не валидно,
    если 1, то валидно и строка типа "1/1/1111",
    если n, то валидно и строка типа "April 10, 1994" а n == номеру месяца в списке months
    """

    flag = 1
    month_in_prompt = ''  # Возможно надо удалить
    # Если flag == 0, то это значит что строка содержит месяц, flag==1 строка типа 1/1/1111
    for month in months:
        if month in s:
            flag = 0
            month_in_prompt = month
            break
    if flag:
        try:
            s = s.split("/")
            day = int(s[1])
            month = int(s[0])
            year = int(s[2])
            if (0 < day <= 31) and (0 < month <= 12) and (0 <= year <= 9999):
                return 1
            else:
                return 0
        except (ValueError, IndexError):
            return 0
    else:
        try:
            s = s[len(month_in_prompt) + 1:]
            s = s.split(", ")
            year = int(s[1])
            day = int(s[0])
            if (0 < day <= 31) and (0 <= year <= 9999):
                return months.index(month_in_prompt) if month_in_prompt != "January" else -12
        except (ValueError, IndexError):
            return 0


def date_format(s: str, mode: int) -> str:
    if mode == 1:
        s = s.split("/")
        year = s[2]
        month = int(s[0])
        day = int(s[1])
        return f"{year}-{month:02}-{day:02}"
    else:
        s = s[len(months[mode]) + 1:]
        s = s.split(", ")
        year = s[1]
        if mode == -12:
            month = 1
        else:
            month = mode + 1
        day = int(s[0])
        return f"{year}-{month:02}-{day:02}"


def main():
    while True:
        date = input("Date: ").strip()
        switch = is_valid(date)
        if switch:
            break
    print(date_format(date, switch))


main()
