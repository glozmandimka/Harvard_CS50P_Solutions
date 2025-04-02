import requests
import sys


def main():
    try:
        if len(sys.argv) != 2:
            sys.exit("Missing command-line argument")
        number = float(sys.argv[1])
        try:
            bitcoin = requests.get("https://api.coincap.io/v2/assets/bitcoin")
            price = float(bitcoin.json()["data"]["priceUsd"])
            answer = price * number
            print(f"${answer:,.4f}")
        except requests.RequestException:
            sys.exit("Have problem with connection")

    except ValueError:
        sys.exit("Command-line argument is not a number")


main()
