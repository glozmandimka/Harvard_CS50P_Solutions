import random


def main():
    level = get_level()
    counter = 0  # Отвечает за количество решенных задач
    for _ in range(10):
        pointer = 0  # Отвечает за количество попыток 3 шт максимум
        x = generate_integer(level)
        y = generate_integer(level)
        ans = x + y
        while pointer != 3:
            try:
                prompt = int(input(f"{x} + {y} = "))
                if prompt == ans:
                    counter += 1
                    break
                else:
                    print("EEE")
            except ValueError:
                print("EEE")
            pointer += 1
        else:
            print(f"{x} + {y} = {ans}")
    print(f"Score: {counter}")


def get_level() -> int:
    while True:
        try:
            level = int(input("Level: "))
            if level in [1, 2, 3]:
                return level
        except ValueError:
            pass


def generate_integer(level: int) -> int:
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        return random.randint(100, 999)


if __name__ == "__main__":
    main()
