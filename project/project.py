from colorama import Fore, init
from pyfiglet import Figlet
from tabulate import tabulate
import csv
import re


class User:
    def __init__(self, login, password, balance):
        self.login = login
        self.password = password
        self.balance = balance

    @classmethod
    def get_user(cls, login, password, balance):
        return User(login, password, balance)

    @property
    def login(self):
        return self._login

    @login.setter
    def login(self, login):
        if len(login) < 14:
            raise ValueError("Login length is less than 14")
        if re.search(r".*@gmail.com$", login):
            self._login = login
        else:
            raise ValueError("Login does not meet requirements")

    @property
    def password(self):
        return self._password

    @password.setter
    def password(self, password):
        if len(password) < 8:
            raise ValueError("Password is too short")
        password_upper_flag = bool([x for x in password if x.isupper()])
        if not password_upper_flag:
            raise ValueError("The password is missing a capital letter")
        if not re.search(r"\d", password):
            raise ValueError("The password is missing a number")
        self._password = password

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, balance):
        if not str(balance).isdigit():
            raise TypeError("The balance value must be an integer.")
        self._balance = balance


def contour(definition: str):
    table = [[f" {definition} "]]
    total = "\n" + tabulate(table, tablefmt="rst") + "\n"
    return total


def start_menu():
    table = [[1, "Registration"], [2, "Authentication"], [3, "Finish program"]]
    return tabulate(table, headers=["Option", "Action"], tablefmt="grid", numalign="left")


def show_balance(current_user: User):
    print()
    table = [["Current balance"], [f"{current_user.balance}$"]]
    return tabulate(table, headers="firstrow", tablefmt="grid", numalign="left")


def registration(users_list: list, busy_logins: list):
    while True:
        table = [["Login", "* In format 'dima@gmail.com'\n* Not less than 14 characters"],
                 ["Password",
                  "* Not less than 8 characters\n* At least 1 capital letter\n* At least 1 digit"]]
        print(tabulate(table, headers=["Parameter", "Requirements"], tablefmt="grid", numalign="left"))
        login = input("Enter login: ")
        password = input("Enter password: ")
        balance = input("Enter current balance in dollars: ")
        try:
            if login in busy_logins:
                raise ValueError("This login is already taken")
            if user := User.get_user(login, password, balance):
                users_list.append({"login": user.login, "password": user.password, "balance": user.balance})
                return users_list
        except (ValueError, TypeError) as error:
            print(f"{Fore.RED}{contour(str(error))}")


def authentication(users: list) -> User:
    login = input("Enter login: ")
    password = input("Enter password: ")
    login_flag = False
    password_flag = False
    pointer = 0
    balance = 0
    while not (login_flag and password_flag) and pointer < len(users):
        if users[pointer]["login"] == login:
            login_flag = True
            balance = users[pointer]["balance"]
        if users[pointer]["password"] == password:
            password_flag = True
        pointer += 1
    if login_flag and password_flag:
        print(Fore.GREEN + contour(f"Welcome, {login[:-10].title()}"))
        return User(login, password, balance)
    elif login_flag and not password_flag:
        print(Fore.RED + contour("Incorrect password"))
        pass
    elif (not login_flag and password_flag) or (not login_flag and not password_flag):
        print(Fore.RED + contour("There is no user with this login."))
        pass


def menu():
    table = [[1, "Show balance"], [2, "Refill the balance"], [3, "Withdraw money"],
             [4, "Transfer to another user"], [5, "Delete account"], [6, "Return to main menu"]]
    print(tabulate(table, headers=["Option", "Action"], tablefmt="grid", numalign="left"))
    return input("Select an option: ")


def users_list_from_file():
    total = []
    try:
        with open("users.csv", 'r', newline='') as file:
            reader = csv.DictReader(file)
            for user in reader:
                total.append({"login": user['login'], "password": user['password'], "balance": user['balance']})
            return total
    except IOError:
        return total


def upgrade_file(users_list):
    with open("users.csv", 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=["login", "password", "balance"])
        writer.writeheader()
        for user in users_list:
            writer.writerow(user)


def get_money(users_list: list, current_user: User):
    while True:
        try:
            x = input("What amount do you want to deposit: ")
            if not x[1:].isdigit():
                raise ValueError(Fore.RED + "Enter an integer")
            if not x.isdigit() and x[1:].isdigit():
                if int(x) <= 0:
                    raise ValueError(Fore.RED + "The amount must be greater than 0")
            for user in users_list:
                if current_user.login == user["login"]:
                    current_user.balance = str(int(current_user.balance) + int(x))
                    user["balance"] = current_user.balance
                    print(Fore.GREEN + contour("Operation was completed successfully"))
                    break
            break
        except (ValueError, TypeError) as error:
            print(f"{Fore.RED}{contour(str(error))}")
    return users_list


def withdraw_money(users_list: list, current_user: User) -> list:
    while True:
        try:
            x = input("What amount do you want to withdraw: ")
            if not x[1:].isdigit():
                raise ValueError(Fore.RED + "Enter an integer")
            if not x.isdigit() and x[1:].isdigit():
                if int(x) <= 0:
                    raise ValueError(Fore.RED + "The amount must be greater than 0")
            if int(x) > int(current_user.balance):
                raise ValueError(Fore.RED + "You don't have enough funds")
            for user in users_list:
                if current_user.login == user["login"]:
                    current_user.balance = str(int(current_user.balance) - int(x))
                    user["balance"] = current_user.balance
                    print(Fore.GREEN + contour("The amount has been successfully withdrawn."))
                    break
            break
        except (ValueError, TypeError) as error:
            print(f"{Fore.RED}{contour(str(error))}")
    return users_list


def show_logo():
    logo = Figlet(font="slant")
    return logo.renderText("Bank")


def main():
    init(autoreset=True)
    print(show_logo())
    users_list = users_list_from_file()
    busy_logins = [user["login"] for user in users_list]
    while True:
        print(start_menu())
        match input("Select an option: "):
            case "1":
                users_list = registration(users_list, busy_logins)
                busy_logins = [user["login"] for user in users_list]
                upgrade_file(users_list)
                print(Fore.GREEN + contour("You have successfully registered"))
            case "2":
                if current_user := authentication(users_list):
                    menu_flag = True
                    while menu_flag:
                        match menu():
                            case "1":
                                print(show_balance(current_user))
                                print()
                            case "2":
                                users_list = get_money(users_list, current_user)
                                upgrade_file(users_list)
                            case "3":
                                users_list = withdraw_money(users_list, current_user)
                                upgrade_file(users_list)
                            case "4":
                                while True:
                                    try:
                                        user_to_send = input("Enter user login: ")
                                        if user_to_send not in busy_logins:
                                            raise ValueError(
                                                "User with this login not found")
                                        for user in users_list:
                                            if user_to_send == user["login"]:
                                                user_to_send = User(user["login"], user["password"], user["balance"])
                                        transfer_amount = input("Enter the amount to transfer:")
                                        if not transfer_amount[1:].isdigit():
                                            raise ValueError("Enter an integer")
                                        if not transfer_amount.isdigit() and transfer_amount[1:].isdigit():
                                            if int(transfer_amount) <= 0:
                                                raise ValueError("The amount must be greater than 0")
                                        if int(transfer_amount) > int(current_user.balance):
                                            raise ValueError("You don't have enough funds")
                                        current_user.balance = str(int(current_user.balance) - int(transfer_amount))
                                        user_to_send.balance = str(int(user_to_send.balance) + int(transfer_amount))
                                        for user in users_list:
                                            if user["login"] == current_user.login:
                                                user["balance"] = current_user.balance
                                            elif user["login"] == user_to_send.login:
                                                user["balance"] = user_to_send.balance
                                        print(Fore.GREEN + contour("The amount has been successfully transferred"))
                                        upgrade_file(users_list)
                                        break
                                    except ValueError as error:
                                        print(f"{Fore.RED}{contour(str(error))}")
                            case "5":
                                while True:
                                    try:
                                        print("\nAre you sure you want to delete this account?")
                                        table = [[1, "Confirm"], [2, "Cancel"]]
                                        print(tabulate(table, headers=["Option", "Action"], tablefmt="grid",
                                                       numalign="left"))
                                        confirmation = input("Select action: ")
                                        if confirmation not in ["1", "2"]:
                                            raise ValueError("Enter 1 or 2")
                                        if confirmation == "1":
                                            users_list.remove(
                                                {"login": current_user.login, "password": current_user.password,
                                                 "balance": current_user.balance})
                                            print(Fore.GREEN + contour("Account successfully deleted"))
                                            upgrade_file(users_list)
                                            menu_flag = False
                                            break
                                        elif confirmation == "2":
                                            print()
                                            break
                                    except ValueError as error:
                                        print(f"{Fore.RED}{contour(str(error))}")
                            case ("6"):
                                print()
                                menu_flag = False
            case "3":
                break
    print(contour("Thank you for using the program"))


if __name__ == "__main__":
    main()
