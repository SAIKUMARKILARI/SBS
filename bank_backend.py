# ---------- Imports and constants ----------
import json  # json module: converts Python dictionaries to text and back for the data file
import os  # os module: lets the program check whether a file exists on the disk

DATA_FILE = "bank_data.json"  # name of the file where all accounts are stored


# ---------- Account classes ----------
class Account:  # parent (base) class holding everything common to all account types
    def __init__(self, username, password, age):  # constructor: runs when a new Account object is created
        self.username = username  # store the username given at account creation
        self.password = password  # store the password (plain text, for learning only)
        self.age = age  # store the age of the account holder
        self.balance = 0  # every new account starts with zero money
        self.account_type = "Account"  # label for the account type, changed by child classes
        self.history = []  # empty list that will hold one text line per transaction

    def check_withdraw(self, amount):  # rule check: can this amount be taken out?
        if amount > self.balance:  # the user asks for more than the balance
            return "Not enough balance."  # return an error message
        return ""  # empty text means no error, so the withdrawal is allowed

    def deposit(self, amount):  # add money to this account
        if amount <= 0:  # zero or negative deposits make no sense
            return False, "Amount must be more than 0."  # report failure with a message
        self.balance = self.balance + amount  # increase the balance by the amount
        self.history.append("Deposited " + str(amount))  # record the transaction as a text line
        return True, "Deposit successful."  # report success with a message

    def withdraw(self, amount):  # take money out of this account
        if amount <= 0:  # zero or negative withdrawals make no sense
            return False, "Amount must be more than 0."  # report failure with a message
        error = self.check_withdraw(amount)  # ask the rule check (child classes may change it)
        if error != "":  # the rule check returned an error message
            return False, error  # report failure with that message
        self.balance = self.balance - amount  # decrease the balance by the amount
        self.history.append("Withdrew " + str(amount))  # record the transaction as a text line
        return True, "Withdraw successful."  # report success with a message

    def to_dict(self):  # convert the object to a dictionary so JSON can store it
        return {  # start of the dictionary that is returned
            "username": self.username,  # key and value for the username
            "password": self.password,  # key and value for the password
            "age": self.age,  # key and value for the age
            "balance": self.balance,  # key and value for the balance
            "account_type": self.account_type,  # key and value for the account type
            "history": self.history,  # key and value for the transaction list
        }  # end of the dictionary


class CurrentAccount(Account):  # child class: current account, inherits everything from Account
    def __init__(self, username, password, age):  # constructor with the same inputs as Account
        super().__init__(username, password, age)  # run the parent constructor to set the common fields
        self.account_type = "Current"  # replace the label with Current


class SavingsAccount(Account):  # child class: savings account, inherits everything from Account
    def __init__(self, username, password, age):  # constructor with the same inputs as Account
        super().__init__(username, password, age)  # run the parent constructor to set the common fields
        self.account_type = "Savings"  # replace the label with Savings
        self.minimum_balance = 100  # amount that must always stay in a savings account

    def check_withdraw(self, amount):  # replaces (overrides) the parent rule check
        if self.balance - amount < self.minimum_balance:  # balance would fall below the minimum
            return "Savings account must keep a minimum balance of " + str(self.minimum_balance) + "."  # return the error message
        return ""  # empty text means no error, so the withdrawal is allowed


# ---------- Bank class ----------
class Bank:  # the bank stores all accounts and handles actions between accounts
    def __init__(self):  # constructor: runs when Bank() is created
        self.accounts = {}  # dictionary that maps username to Account object
        self.minimum_age = 18  # youngest age allowed to open an account
        self.load()  # read any saved accounts from the JSON file

    def save(self):  # write all accounts to the JSON file
        data = {}  # empty dictionary that will hold every account as a dictionary
        for username in self.accounts:  # go through every username in the bank
            data[username] = self.accounts[username].to_dict()  # convert that account and store it
        with open(DATA_FILE, "w") as f:  # open the file for writing, closes automatically
            json.dump(data, f, indent=4)  # write the dictionary as neat JSON text

    def load(self):  # read accounts from the JSON file into Account objects
        if not os.path.exists(DATA_FILE):  # first run: the file does not exist yet
            return  # nothing to load, so leave the accounts empty
        with open(DATA_FILE, "r") as f:  # open the file for reading, closes automatically
            data = json.load(f)  # convert the file text into a Python dictionary
        for username in data:  # go through every saved username
            d = data[username]  # get the saved details of that user
            if d["account_type"] == "Current":  # this user had a current account
                account = CurrentAccount(d["username"], d["password"], d["age"])  # rebuild a CurrentAccount object
            else:  # otherwise it was a savings account
                account = SavingsAccount(d["username"], d["password"], d["age"])  # rebuild a SavingsAccount object
            account.balance = d["balance"]  # restore the saved balance
            account.history = d["history"]  # restore the saved transaction list
            self.accounts[username] = account  # put the account back into the bank

    def check_age(self, age):  # check if the age is allowed to open an account
        if age <= 0 or age > 120:  # age is not a believable number
            return "Please enter a valid age."  # return an error message
        if age < self.minimum_age:  # age is below the allowed minimum
            return "Sorry, you must be at least " + str(self.minimum_age) + " years old to open an account."  # return an error message
        return ""  # empty text means the age is fine

    def create_account(self, username, password, age, account_type):  # open a new account
        error = self.check_age(age)  # validate the age first
        if error != "":  # the age check failed
            return False, error  # report failure with that message
        if username == "" or password == "":  # one of the fields was left empty
            return False, "Username and password cannot be empty."  # report failure with a message
        if username in self.accounts:  # another user already has this username
            return False, "That username is already taken."  # report failure with a message
        if account_type == "Current":  # user chose the current account
            self.accounts[username] = CurrentAccount(username, password, age)  # create and store a CurrentAccount
        else:  # otherwise user chose savings
            self.accounts[username] = SavingsAccount(username, password, age)  # create and store a SavingsAccount
        self.save()  # write the new account to the JSON file
        return True, "Account created! You can log in now."  # report success with a message

    def login(self, username, password):  # check the login details
        if username in self.accounts:  # the username exists
            account = self.accounts[username]  # get that user's account
            if account.password == password:  # the password matches
                return account  # login success: give back the account object
        return None  # login failed: give back nothing

    def transfer(self, sender, receiver_name, amount):  # move money from the sender to another user
        if receiver_name not in self.accounts:  # the receiver username does not exist
            return False, "That user does not exist."  # report failure with a message
        if receiver_name == sender.username:  # user is trying to send money to themselves
            return False, "You cannot send money to yourself."  # report failure with a message
        if amount <= 0:  # zero or negative transfers make no sense
            return False, "Amount must be more than 0."  # report failure with a message
        error = sender.check_withdraw(amount)  # apply the sender's withdrawal rule
        if error != "":  # the rule check returned an error message
            return False, error  # report failure with that message
        receiver = self.accounts[receiver_name]  # get the receiver's account object
        sender.balance = sender.balance - amount  # take the money from the sender
        receiver.balance = receiver.balance + amount  # give the money to the receiver
        sender.history.append("Sent " + str(amount) + " to " + receiver_name)  # record the transfer for the sender
        receiver.history.append("Received " + str(amount) + " from " + sender.username)  # record the transfer for the receiver
        return True, "Transfer successful."  # report success with a message
