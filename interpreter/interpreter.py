expression = input("Expression: ").split()


def calculation(task: list) -> float:
    a = int(task[0])
    sign = task[1]
    b = int(task[2])
    if sign == '+':
        return round(float(a + b), 1)
    elif sign == '-':
        return round(float(a - b), 1)
    elif sign == '/':
        return round(float(a / b), 1)
    elif sign == '*':
        return round(float(a * b), 1)


print(calculation(expression))
