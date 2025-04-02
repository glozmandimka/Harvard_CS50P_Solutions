from sys import exit, argv
import csv


def main():
    if valid_start():
        with open(argv[1], 'r') as file1, open(argv[2], 'w', newline='') as file2:
            reader = csv.DictReader(file1)
            writer = csv.DictWriter(file2, fieldnames=["first", "last", "house"])
            writer.writeheader()
            for line in reader:
                tmp = line["name"].split(',')
                last = tmp[0].strip()
                first = tmp[1].strip()
                house = line['house'].strip()
                writer.writerow({"first": first, "last": last, "house": house})


def valid_start():
    if len(argv) < 3:
        exit("Too few command-line arguments")
    elif len(argv) > 3:
        exit("Too many command-line arguments")
    try:
        open(argv[1])
    except FileNotFoundError:
        exit(f"Could not read {argv[1]}")
    return True


if __name__ == "__main__":
    main()
