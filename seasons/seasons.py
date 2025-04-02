from sys import exit
import datetime
import operator
import inflect


def main():
    user_prompt = input("Date of Birth: ")
    birth = get_date(user_prompt)
    now = datetime.date.today()
    age_days = operator.sub(now, birth)
    print(format_minute(age_days))


def format_minute(days):
    total_minute = 24 * 60 * days.days
    p = inflect.engine()
    return f"{p.number_to_words(total_minute, andword='').capitalize()} minutes"


def get_date(prompt):
    try:
        total = [int(i) for i in prompt.split("-")]
        birthday = datetime.date(total[0], total[1], total[2])
    except ValueError:
        exit("Invalid date")
    return birthday


if __name__ == "__main__":
    main()
