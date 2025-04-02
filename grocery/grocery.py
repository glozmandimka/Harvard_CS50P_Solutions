def main():
    dictionary = dict()
    while True:
        try:
            item = input().upper()
            dictionary[item] = dictionary.get(item, 0) + 1
        except EOFError:
            for key in sorted(dictionary.keys()):
                print(f"{dictionary[key]} {key}")
            break


main()
