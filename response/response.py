from validators import email


def main():
    print("Valid" if email(input("What's your email address? ")) else "Invalid")


if __name__ == "__main__":
    main()
