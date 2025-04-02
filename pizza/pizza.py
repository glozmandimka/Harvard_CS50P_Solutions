from sys import exit, argv
from tabulate import tabulate
import csv


def main():
    if valid_launch():
        items = list()
        with open(argv[1]) as file:
            text = csv.reader(file)
            for dict1 in text:
                items.append(dict1)
        table = items[1:]
        headers = items[0]
        print(tabulate(table, headers, tablefmt="grid"))


def valid_launch():
    if len(argv) < 2:
        exit("Too few command-line arguments")
    elif len(argv) > 2:
        exit("Too many command-line arguments")
    if argv[1][-4:] != ".csv":
        exit("Not a CSV file")
    try:
        open(argv[1])
    except FileNotFoundError:
        exit("File does not exist")
    return True


if __name__ == "__main__":
    main()
