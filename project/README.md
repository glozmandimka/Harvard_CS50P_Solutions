# Bank

The program in which the user can create accounts with a username and password for secure
access to their balance, as well as for the ability to transfer funds to other users. The program
interacts with `users.csv` to authenticate users.

[Video Demo](https://www.youtube.com/) <--- !!!Надо вставить ссылку на мое видео!!!

### **Project structure:**

- `project.py`: The main Python script
- `users.csv`: Stores users
- `test_project.py`: Unit tests
- `requirements.txt`: Necessary libraries
- `README.md`: Documentation for the project

### **Functionality and usage:**

- **Authentication:** implemented functions for logging in using credentials, registering a new account
- **Auto Save**: Save all users to `users.csv` file
- **Upon startup:** you will be greeted by the main menu, where you can register a new account, log into an existing
  one, or terminate the program
- **When logging in:** the following functions are available to the user:
    - View balance
    - Balance replenishment
    - Withdrawing money from the balance
    - Transfer to another user
    - Deleting an account
    - Exit to the main menu

### **Registration conditions:**

- **Login:**
    - The login length must be at least 14 characters
    - Login must be in the format _"username@gmail.com"_. Where _username_ is any desired username
- **Password:**
    - The password length must be at least 8 characters
    - There must be at least one capital letter among the symbols
    - There must be at least 1 digit among the symbols
- **Balance:**
    - The balance value must be an integer<br/>

If any of these requirements are not met, you will be prompted to enter a new login, password and balance

### **Libraries:**

- `colorama` (Version 0.4.6): For color output in console
- `pyfiglet` (Version 1.0.2) : To display the welcome logo
- `tabulate` (Version 0.9.0): For formatting tables
