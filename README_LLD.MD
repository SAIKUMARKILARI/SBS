# Simple Banking System - Low Level Design (LLD)

Every line of code is explained below. Line numbers refer to the files in the `with_documentation` folder. The same explanation is written as a comment at the end of that line in the code itself.

## App.py

Front end. Streamlit runs this file from top to bottom after every click. It builds the page, collects user input, calls the backend and shows the result.

Total lines: 94, lines of code: 72


### Imports and page setup

| Line | Code | Explanation |
|---|---|---|
| 2 | `import streamlit as st` | streamlit library, imported with the short name st |
| 3 | `from bank_backend import Bank` | import the Bank class from our backend file |
| 5 | `st.set_page_config(page_title="Simple Bank")` | set the text shown on the browser tab |
| 6 | `st.title("Simple Bank")` | big heading at the top of the page |
| 8 | `bank = Bank()` | create the Bank object; its constructor loads accounts from the JSON file |

### Show the message left by the previous action

| Line | Code | Explanation |
|---|---|---|
| 11 | `if "msg" in st.session_state:` | a message was saved by the previous click |
| 12 | &nbsp;&nbsp;&nbsp;&nbsp;`ok, text = st.session_state.pop("msg")` | take the message out of memory and split it into ok and text |
| 13 | &nbsp;&nbsp;&nbsp;&nbsp;`if ok:` | the action succeeded |
| 14 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`st.success(text)` | show a green success box |
| 15 | &nbsp;&nbsp;&nbsp;&nbsp;`else:` | the action failed |
| 16 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`st.error(text)` | show a red error box |

### Helper function

| Line | Code | Explanation |
|---|---|---|
| 20 | `def done(result):` | finish an action; result is the (ok, message) pair from the backend |
| 21 | &nbsp;&nbsp;&nbsp;&nbsp;`st.session_state["msg"] = result` | remember the message so it can be shown after the page refresh |
| 22 | &nbsp;&nbsp;&nbsp;&nbsp;`if result[0]:` | result[0] is ok, True only when the action worked |
| 23 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`bank.save()` | write the updated accounts to the JSON file |
| 24 | &nbsp;&nbsp;&nbsp;&nbsp;`st.rerun()` | refresh the page so the new balance is displayed |

### Screen when nobody is logged in

| Line | Code | Explanation |
|---|---|---|
| 28 | `if "user" not in st.session_state or st.session_state["user"] not in bank.accounts:` | nobody is logged in |
| 29 | &nbsp;&nbsp;&nbsp;&nbsp;`login_tab, create_tab = st.tabs(["Login", "Create account"])` | make two tabs and name them |
| 31 | &nbsp;&nbsp;&nbsp;&nbsp;`with login_tab:` | everything below goes inside the Login tab |
| 32 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`username = st.text_input("Username", key="login_user")` | text box for the username |
| 33 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`password = st.text_input("Password", type="password", key="login_pass")` | password box that hides the typing |
| 34 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if st.button("Login"):` | runs when the Login button is clicked |
| 35 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`account = bank.login(username, password)` | ask the bank to check the details |
| 36 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if account is None:` | the bank found no matching account |
| 37 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`st.error("Wrong username or password.")` | show a red error box |
| 38 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`else:` | the details were correct |
| 39 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`st.session_state["user"] = account.username` | remember who is logged in |
| 40 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`st.rerun()` | refresh the page to show the account screen |
| 42 | &nbsp;&nbsp;&nbsp;&nbsp;`with create_tab:` | everything below goes inside the Create account tab |
| 43 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`age = st.number_input("Age", min_value=0, max_value=120, step=1, key="new_age")` | number box for the age |
| 44 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`account_type = st.radio(` | radio buttons to choose the account type |
| 45 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`"Account type",` | label shown above the radio buttons |
| 46 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`["Current", "Savings"],` | the two choices |
| 47 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`captions=["Withdraw all your money", "Must keep minimum balance of 100"],` | small hint under each choice |
| 48 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`)` | end of the radio buttons |
| 49 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`new_user = st.text_input("Choose a username", key="new_user")` | text box for the new username |
| 50 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`new_pass = st.text_input("Choose a password", type="password", key="new_pass")` | password box for the new password |
| 51 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if st.button("Create account"):` | runs when the Create account button is clicked |
| 52 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`ok, text = bank.create_account(new_user, new_pass, int(age), account_type)` | ask the bank to create the account |
| 53 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if ok:` | the account was created |
| 54 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`st.success(text)` | show a green success box |
| 55 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`else:` | the bank rejected the details |
| 56 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`st.error(text)` | show a red error box |

### Screen when a user is logged in

| Line | Code | Explanation |
|---|---|---|
| 59 | `else:` | someone is logged in |
| 60 | &nbsp;&nbsp;&nbsp;&nbsp;`account = bank.accounts[st.session_state["user"]]` | get the logged-in user's account object |
| 62 | &nbsp;&nbsp;&nbsp;&nbsp;`st.sidebar.write("Logged in as **" + account.username + "**")` | show the username in the sidebar |
| 63 | &nbsp;&nbsp;&nbsp;&nbsp;`st.sidebar.write(account.account_type + " account")` | show the account type in the sidebar |
| 64 | &nbsp;&nbsp;&nbsp;&nbsp;`if st.sidebar.button("Logout"):` | runs when the Logout button is clicked |
| 65 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`del st.session_state["user"]` | forget who was logged in |
| 66 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`st.rerun()` | refresh the page to show the login screen |
| 68 | &nbsp;&nbsp;&nbsp;&nbsp;`st.metric("Balance", account.balance)` | show the current balance in a large box |
| 70 | &nbsp;&nbsp;&nbsp;&nbsp;`deposit_tab, withdraw_tab, transfer_tab, history_tab = st.tabs(` | make four tabs |
| 71 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`["Deposit", "Withdraw", "Transfer", "History"]` | names of the four tabs |
| 72 | &nbsp;&nbsp;&nbsp;&nbsp;`)` | end of the tabs |
| 74 | &nbsp;&nbsp;&nbsp;&nbsp;`with deposit_tab:` | everything below goes inside the Deposit tab |
| 75 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`amount = st.number_input("Amount", min_value=0.0, step=10.0, key="dep_amount")` | number box for the amount |
| 76 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if st.button("Deposit"):` | runs when the Deposit button is clicked |
| 77 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`done(account.deposit(amount))` | deposit the money, then save and refresh |
| 79 | &nbsp;&nbsp;&nbsp;&nbsp;`with withdraw_tab:` | everything below goes inside the Withdraw tab |
| 80 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`amount = st.number_input("Amount", min_value=0.0, step=10.0, key="wd_amount")` | number box for the amount |
| 81 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if st.button("Withdraw"):` | runs when the Withdraw button is clicked |
| 82 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`done(account.withdraw(amount))` | withdraw the money, then save and refresh |
| 84 | &nbsp;&nbsp;&nbsp;&nbsp;`with transfer_tab:` | everything below goes inside the Transfer tab |
| 85 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`receiver = st.text_input("Send to which username?", key="tr_user")` | text box for the receiver username |
| 86 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`amount = st.number_input("Amount", min_value=0.0, step=10.0, key="tr_amount")` | number box for the amount |
| 87 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if st.button("Send"):` | runs when the Send button is clicked |
| 88 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`done(bank.transfer(account, receiver, amount))` | transfer the money, then save and refresh |
| 90 | &nbsp;&nbsp;&nbsp;&nbsp;`with history_tab:` | everything below goes inside the History tab |
| 91 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if len(account.history) == 0:` | the user has no transactions |
| 92 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`st.info("No transactions yet.")` | show a blue information box |
| 93 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`for line in reversed(account.history):` | go through the history, newest first |
| 94 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`st.write("- " + line)` | show one transaction as a bullet line |

## bank_backend.py

Backend. Contains the account classes, the Bank class, the banking rules and the saving and loading of the JSON file. It has no knowledge of the web page.

Total lines: 142, lines of code: 119


### Imports and constants

| Line | Code | Explanation |
|---|---|---|
| 2 | `import json` | json module: converts Python dictionaries to text and back for the data file |
| 3 | `import os` | os module: lets the program check whether a file exists on the disk |
| 5 | `DATA_FILE = "bank_data.json"` | name of the file where all accounts are stored |

### Account classes

| Line | Code | Explanation |
|---|---|---|
| 9 | `class Account:` | parent (base) class holding everything common to all account types |
| 10 | &nbsp;&nbsp;&nbsp;&nbsp;`def __init__(self, username, password, age):` | constructor: runs when a new Account object is created |
| 11 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.username = username` | store the username given at account creation |
| 12 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.password = password` | store the password (plain text, for learning only) |
| 13 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.age = age` | store the age of the account holder |
| 14 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.balance = 0` | every new account starts with zero money |
| 15 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.account_type = "Account"` | label for the account type, changed by child classes |
| 16 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.history = []` | empty list that will hold one text line per transaction |
| 18 | &nbsp;&nbsp;&nbsp;&nbsp;`def check_withdraw(self, amount):` | rule check: can this amount be taken out? |
| 19 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if amount > self.balance:` | the user asks for more than the balance |
| 20 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return "Not enough balance."` | return an error message |
| 21 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return ""` | empty text means no error, so the withdrawal is allowed |
| 23 | &nbsp;&nbsp;&nbsp;&nbsp;`def deposit(self, amount):` | add money to this account |
| 24 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if amount <= 0:` | zero or negative deposits make no sense |
| 25 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return False, "Amount must be more than 0."` | report failure with a message |
| 26 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.balance = self.balance + amount` | increase the balance by the amount |
| 27 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.history.append("Deposited " + str(amount))` | record the transaction as a text line |
| 28 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return True, "Deposit successful."` | report success with a message |
| 30 | &nbsp;&nbsp;&nbsp;&nbsp;`def withdraw(self, amount):` | take money out of this account |
| 31 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if amount <= 0:` | zero or negative withdrawals make no sense |
| 32 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return False, "Amount must be more than 0."` | report failure with a message |
| 33 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`error = self.check_withdraw(amount)` | ask the rule check (child classes may change it) |
| 34 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if error != "":` | the rule check returned an error message |
| 35 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return False, error` | report failure with that message |
| 36 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.balance = self.balance - amount` | decrease the balance by the amount |
| 37 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.history.append("Withdrew " + str(amount))` | record the transaction as a text line |
| 38 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return True, "Withdraw successful."` | report success with a message |
| 40 | &nbsp;&nbsp;&nbsp;&nbsp;`def to_dict(self):` | convert the object to a dictionary so JSON can store it |
| 41 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return {` | start of the dictionary that is returned |
| 42 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`"username": self.username,` | key and value for the username |
| 43 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`"password": self.password,` | key and value for the password |
| 44 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`"age": self.age,` | key and value for the age |
| 45 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`"balance": self.balance,` | key and value for the balance |
| 46 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`"account_type": self.account_type,` | key and value for the account type |
| 47 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`"history": self.history,` | key and value for the transaction list |
| 48 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`}` | end of the dictionary |
| 51 | `class CurrentAccount(Account):` | child class: current account, inherits everything from Account |
| 52 | &nbsp;&nbsp;&nbsp;&nbsp;`def __init__(self, username, password, age):` | constructor with the same inputs as Account |
| 53 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`super().__init__(username, password, age)` | run the parent constructor to set the common fields |
| 54 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.account_type = "Current"` | replace the label with Current |
| 57 | `class SavingsAccount(Account):` | child class: savings account, inherits everything from Account |
| 58 | &nbsp;&nbsp;&nbsp;&nbsp;`def __init__(self, username, password, age):` | constructor with the same inputs as Account |
| 59 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`super().__init__(username, password, age)` | run the parent constructor to set the common fields |
| 60 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.account_type = "Savings"` | replace the label with Savings |
| 61 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.minimum_balance = 100` | amount that must always stay in a savings account |
| 63 | &nbsp;&nbsp;&nbsp;&nbsp;`def check_withdraw(self, amount):` | replaces (overrides) the parent rule check |
| 64 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if self.balance - amount < self.minimum_balance:` | balance would fall below the minimum |
| 65 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return "Savings account must keep a minimum balance of " + str(self.minimum_balance) + "."` | return the error message |
| 66 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return ""` | empty text means no error, so the withdrawal is allowed |

### Bank class

| Line | Code | Explanation |
|---|---|---|
| 70 | `class Bank:` | the bank stores all accounts and handles actions between accounts |
| 71 | &nbsp;&nbsp;&nbsp;&nbsp;`def __init__(self):` | constructor: runs when Bank() is created |
| 72 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.accounts = {}` | dictionary that maps username to Account object |
| 73 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.minimum_age = 18` | youngest age allowed to open an account |
| 74 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.load()` | read any saved accounts from the JSON file |
| 76 | &nbsp;&nbsp;&nbsp;&nbsp;`def save(self):` | write all accounts to the JSON file |
| 77 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`data = {}` | empty dictionary that will hold every account as a dictionary |
| 78 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`for username in self.accounts:` | go through every username in the bank |
| 79 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`data[username] = self.accounts[username].to_dict()` | convert that account and store it |
| 80 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`with open(DATA_FILE, "w") as f:` | open the file for writing, closes automatically |
| 81 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`json.dump(data, f, indent=4)` | write the dictionary as neat JSON text |
| 83 | &nbsp;&nbsp;&nbsp;&nbsp;`def load(self):` | read accounts from the JSON file into Account objects |
| 84 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if not os.path.exists(DATA_FILE):` | first run: the file does not exist yet |
| 85 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return` | nothing to load, so leave the accounts empty |
| 86 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`with open(DATA_FILE, "r") as f:` | open the file for reading, closes automatically |
| 87 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`data = json.load(f)` | convert the file text into a Python dictionary |
| 88 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`for username in data:` | go through every saved username |
| 89 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`d = data[username]` | get the saved details of that user |
| 90 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if d["account_type"] == "Current":` | this user had a current account |
| 91 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`account = CurrentAccount(d["username"], d["password"], d["age"])` | rebuild a CurrentAccount object |
| 92 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`else:` | otherwise it was a savings account |
| 93 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`account = SavingsAccount(d["username"], d["password"], d["age"])` | rebuild a SavingsAccount object |
| 94 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`account.balance = d["balance"]` | restore the saved balance |
| 95 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`account.history = d["history"]` | restore the saved transaction list |
| 96 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.accounts[username] = account` | put the account back into the bank |
| 98 | &nbsp;&nbsp;&nbsp;&nbsp;`def check_age(self, age):` | check if the age is allowed to open an account |
| 99 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if age <= 0 or age > 120:` | age is not a believable number |
| 100 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return "Please enter a valid age."` | return an error message |
| 101 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if age < self.minimum_age:` | age is below the allowed minimum |
| 102 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return "Sorry, you must be at least " + str(self.minimum_age) + " years old to open an account."` | return an error message |
| 103 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return ""` | empty text means the age is fine |
| 105 | &nbsp;&nbsp;&nbsp;&nbsp;`def create_account(self, username, password, age, account_type):` | open a new account |
| 106 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`error = self.check_age(age)` | validate the age first |
| 107 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if error != "":` | the age check failed |
| 108 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return False, error` | report failure with that message |
| 109 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if username == "" or password == "":` | one of the fields was left empty |
| 110 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return False, "Username and password cannot be empty."` | report failure with a message |
| 111 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if username in self.accounts:` | another user already has this username |
| 112 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return False, "That username is already taken."` | report failure with a message |
| 113 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if account_type == "Current":` | user chose the current account |
| 114 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.accounts[username] = CurrentAccount(username, password, age)` | create and store a CurrentAccount |
| 115 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`else:` | otherwise user chose savings |
| 116 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.accounts[username] = SavingsAccount(username, password, age)` | create and store a SavingsAccount |
| 117 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`self.save()` | write the new account to the JSON file |
| 118 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return True, "Account created! You can log in now."` | report success with a message |
| 120 | &nbsp;&nbsp;&nbsp;&nbsp;`def login(self, username, password):` | check the login details |
| 121 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if username in self.accounts:` | the username exists |
| 122 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`account = self.accounts[username]` | get that user's account |
| 123 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if account.password == password:` | the password matches |
| 124 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return account` | login success: give back the account object |
| 125 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return None` | login failed: give back nothing |
| 127 | &nbsp;&nbsp;&nbsp;&nbsp;`def transfer(self, sender, receiver_name, amount):` | move money from the sender to another user |
| 128 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if receiver_name not in self.accounts:` | the receiver username does not exist |
| 129 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return False, "That user does not exist."` | report failure with a message |
| 130 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if receiver_name == sender.username:` | user is trying to send money to themselves |
| 131 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return False, "You cannot send money to yourself."` | report failure with a message |
| 132 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if amount <= 0:` | zero or negative transfers make no sense |
| 133 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return False, "Amount must be more than 0."` | report failure with a message |
| 134 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`error = sender.check_withdraw(amount)` | apply the sender's withdrawal rule |
| 135 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`if error != "":` | the rule check returned an error message |
| 136 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return False, error` | report failure with that message |
| 137 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`receiver = self.accounts[receiver_name]` | get the receiver's account object |
| 138 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`sender.balance = sender.balance - amount` | take the money from the sender |
| 139 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`receiver.balance = receiver.balance + amount` | give the money to the receiver |
| 140 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`sender.history.append("Sent " + str(amount) + " to " + receiver_name)` | record the transfer for the sender |
| 141 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`receiver.history.append("Received " + str(amount) + " from " + sender.username)` | record the transfer for the receiver |
| 142 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`return True, "Transfer successful."` | report success with a message |


