# SBS
[HLD.md](https://github.com/user-attachments/files/36094939/HLD.md)
# Simple Banking System - High Level Design (HLD)

## 1. Project overview

A multi-user banking application with a web front end. Users can create a Current or Savings account, log in, check their balance, deposit, withdraw, transfer money to other users and view their transaction history. All data is stored in a JSON file.

| Item | Value |
|---|---|
| Language | Python |
| Front end | Streamlit |
| Storage | JSON file (`bank_data.json`) |
| Standard modules used | `json`, `os` |
| Programming style | Object oriented (classes and inheritance) |

## 2. File structure

```
Bank_Project/
|-- with_documentation/
|   |-- App.py                  front end, comment on every line
|   |-- bank_backend.py         backend, comment on every line
|   |-- LLD_Line_by_Line.md     low level design (every line explained)
|   `-- HLD.md                  this document
|
`-- without_documentation/
    |-- App.py                  front end, no comments
    `-- bank_backend.py         backend, no comments

bank_data.json                  created automatically at run time (in the folder you run from)
```

| File | Purpose |
|---|---|
| `App.py` | Draws the web page, reads what the user types and clicks, calls the backend, and shows the results |
| `bank_backend.py` | All banking rules and the saving/loading of data. Does not know anything about the web page |
| `bank_data.json` | Permanent storage of all accounts |

## 3. Architecture

```
+-------------------+     calls      +-------------------+    reads/writes    +------------------+
|  App.py           | -------------> |  bank_backend.py  | -----------------> |  bank_data.json  |
|  (Streamlit page) | <------------- |  (classes, rules) | <----------------- |  (storage)       |
+-------------------+  (ok, message) +-------------------+                    +------------------+
```

The front end and the backend are separate, so the page could be replaced (for example by a command line menu) without changing the banking rules.

## 4. Class design

```
Account                      (parent: common fields and actions)
|-- CurrentAccount           (no extra rule)
`-- SavingsAccount           (must keep a minimum balance of 100)

Bank                         (holds all accounts, saves/loads, create, login, transfer)
```

Inheritance and method overriding: `SavingsAccount` replaces `check_withdraw` of `Account`. Because `withdraw` and `transfer` both call `check_withdraw`, the savings rule applies automatically everywhere.

## 5. Business rules

| Rule | Where it is enforced |
|---|---|
| Minimum age is 18, valid age is 1 to 120 | `Bank.check_age` |
| Username and password cannot be empty | `Bank.create_account` |
| Username must be unique | `Bank.create_account` |
| Amount must be more than 0 | `deposit`, `withdraw`, `transfer` |
| Cannot withdraw more than the balance | `Account.check_withdraw` |
| Savings account must keep a balance of at least 100 | `SavingsAccount.check_withdraw` |
| Cannot transfer to yourself or to a user that does not exist | `Bank.transfer` |

## 6. Project work flow

**Start of every page refresh.** Streamlit runs `App.py` from top to bottom after every click. `Bank()` is created and loads the latest data from `bank_data.json`. Any saved message from the previous action is shown. Then the page decides which screen to display.

**Create account**
1. User opens the Create account tab and enters age, account type, username and password.
2. `App.py` calls `bank.create_account(...)`.
3. The backend checks age, empty fields and duplicate username.
4. If valid, it creates a `CurrentAccount` or `SavingsAccount`, saves the JSON file and returns `(True, message)`.
5. The page shows a green or red box.

**Login**
1. User enters username and password.
2. `bank.login(...)` returns the account or `None`.
3. On success the username is stored in `st.session_state["user"]` and the page refreshes into the account screen.

**Deposit / Withdraw**
1. User enters an amount in the tab and clicks the button.
2. `account.deposit(amount)` or `account.withdraw(amount)` runs the checks and updates the balance and history.
3. `done(result)` stores the message, saves the JSON file if the action worked, and refreshes the page so the new balance appears.

**Transfer**
1. User enters the receiver username and amount.
2. `bank.transfer(...)` checks receiver, amount and the sender's withdrawal rule.
3. It subtracts from the sender, adds to the receiver and writes a history line for both.
4. `done(result)` saves and refreshes.

**History.** The History tab prints the account's history list, newest first.

**Logout.** The stored username is deleted from `st.session_state` and the page returns to the login screen.

## 7. Data design

`bank_data.json` is a dictionary with the username as key:

```json
{
    "amy": {
        "username": "amy",
        "password": "pw",
        "age": 25,
        "balance": 300.0,
        "account_type": "Current",
        "history": ["Deposited 500.0", "Sent 200.0 to bob"]
    }
}
```

`Account.to_dict()` turns an object into this dictionary. `Bank.load()` turns it back into `CurrentAccount` or `SavingsAccount` objects based on `account_type`.

## 8. Number of classes and functions

| File | Classes | Methods (functions inside classes) | Module-level functions |
|---|---|---|---|
| `App.py` | 0 | 0 | 1 |
| `bank_backend.py` | 4 | 15 | 0 |
| **Total** | **4** | **15** | **1** |

In total the project has **4 classes** and **16 functions** (methods and module-level functions together).

| Class or function | File | Number of functions | Names |
|---|---|---|---|
| `done` (module level) | `App.py` | 1 | done |
| `Account` | `bank_backend.py` | 5 | __init__, check_withdraw, deposit, withdraw, to_dict |
| `CurrentAccount` | `bank_backend.py` | 1 | __init__ |
| `SavingsAccount` | `bank_backend.py` | 2 | __init__, check_withdraw |
| `Bank` | `bank_backend.py` | 7 | __init__, save, load, check_age, create_account, login, transfer |

## 9. Bottlenecks faced while creating the project

| Bottleneck | Cause | Solution |
|---|---|---|
| Backend could not be used by a web page | Original code used `print()` to show messages, which a web page cannot display | Methods now `return (ok, message)` and the page decides how to show it |
| Objects cannot be stored directly in JSON | JSON only stores dictionaries, lists, text and numbers | Added `to_dict()` for saving and rebuilding objects in `load()` |
| Message disappeared after an action | Streamlit refreshes the whole page after `st.rerun()`, wiping anything just displayed | Message is stored in `st.session_state`, shown on the next run and then removed |
| Balance looked old after a deposit | The balance box was drawn before the button code ran | `done()` refreshes the page after saving so the balance is drawn again |
| Staying logged in between clicks | Streamlit forgets normal variables on every refresh | Logged-in username is kept in `st.session_state` |
| Several users at the same time | Each browser session is separate | `Bank()` reloads from the shared JSON file on every refresh so all users see the same data |
| `ModuleNotFoundError: No module named 'streamlit'` | Streamlit was not installed for the Python that VS Code used | Install with `python -m pip install streamlit` and run with `python -m streamlit run App.py` |
| Streamlit apps cannot be started with the Run button | Streamlit needs its own server to be started | Start with the `streamlit run` command |

## 10. Alternate options

**Front end**

| Option | Notes |
|---|---|
| Command line menu (original version) | Simplest, no extra install, but one user at a time on one computer |
| Tkinter | Desktop window, comes with Python, not a web page |
| Flask or Django | Full web application, more code, needs HTML templates |
| Streamlit (chosen) | Least code for a web page, runs in Python only |

**Storage**

| Option | Notes |
|---|---|
| JSON file (chosen) | Easy to read, good for small projects |
| CSV file | Simple table, awkward for nested data like history |
| SQLite | Real database in a single file, safer for many users, built into Python |
| MySQL or PostgreSQL | Needed for large systems, requires a database server |

**Code design**

| Topic | Chosen | Alternative |
|---|---|---|
| Account types | Inheritance with a child class per type | One class with a `type` field and `if` checks |
| Result of an action | Return `(ok, message)` | Raise exceptions and catch them in the page |
| Saving | Save after every successful action | Save only on exit (risk of losing data) |
| Money type | `float` | Integer paise/cents or `Decimal` to avoid rounding errors |
| Passwords | Plain text | Hashed passwords (needs `hashlib`) |
| Login by | Username | Random account number (using `random`) |
| History | List of text lines | List of dictionaries with date, type and amount (allows date and `datetime` stamps) |

## 11. Limitations and possible improvements

- Passwords are stored as plain text. A real system must hash them.
- Money uses `float`, so very long decimals can show rounding errors.
- Two people clicking at exactly the same moment could overwrite each other's save, because a JSON file has no locking.
- History lines have no date and time.
- There is no admin screen and no way to close an account.

## 12. How to run

```
pip install streamlit
cd with_documentation        (or without_documentation)
python -m streamlit run App.py
```


