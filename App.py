# ---------- Imports and page setup ----------
import streamlit as st  # streamlit library, imported with the short name st
from bank_backend import Bank  # import the Bank class from our backend file

st.set_page_config(page_title="Simple Bank")  # set the text shown on the browser tab
st.title("Simple Bank")  # big heading at the top of the page

bank = Bank()  # create the Bank object; its constructor loads accounts from the JSON file

# ---------- Show the message left by the previous action ----------
if "msg" in st.session_state:  # a message was saved by the previous click
    ok, text = st.session_state.pop("msg")  # take the message out of memory and split it into ok and text
    if ok:  # the action succeeded
        st.success(text)  # show a green success box
    else:  # the action failed
        st.error(text)  # show a red error box


# ---------- Helper function ----------
def done(result):  # finish an action; result is the (ok, message) pair from the backend
    st.session_state["msg"] = result  # remember the message so it can be shown after the page refresh
    if result[0]:  # result[0] is ok, True only when the action worked
        bank.save()  # write the updated accounts to the JSON file
    st.rerun()  # refresh the page so the new balance is displayed


# ---------- Screen when nobody is logged in ----------
if "user" not in st.session_state or st.session_state["user"] not in bank.accounts:  # nobody is logged in
    login_tab, create_tab = st.tabs(["Login", "Create account"])  # make two tabs and name them

    with login_tab:  # everything below goes inside the Login tab
        username = st.text_input("Username", key="login_user")  # text box for the username
        password = st.text_input("Password", type="password", key="login_pass")  # password box that hides the typing
        if st.button("Login"):  # runs when the Login button is clicked
            account = bank.login(username, password)  # ask the bank to check the details
            if account is None:  # the bank found no matching account
                st.error("Wrong username or password.")  # show a red error box
            else:  # the details were correct
                st.session_state["user"] = account.username  # remember who is logged in
                st.rerun()  # refresh the page to show the account screen

    with create_tab:  # everything below goes inside the Create account tab
        age = st.number_input("Age", min_value=0, max_value=120, step=1, key="new_age")  # number box for the age
        account_type = st.radio(  # radio buttons to choose the account type
            "Account type",  # label shown above the radio buttons
            ["Current", "Savings"],  # the two choices
            captions=["Withdraw all your money", "Must keep minimum balance of 100"],  # small hint under each choice
        )  # end of the radio buttons
        new_user = st.text_input("Choose a username", key="new_user")  # text box for the new username
        new_pass = st.text_input("Choose a password", type="password", key="new_pass")  # password box for the new password
        if st.button("Create account"):  # runs when the Create account button is clicked
            ok, text = bank.create_account(new_user, new_pass, int(age), account_type)  # ask the bank to create the account
            if ok:  # the account was created
                st.success(text)  # show a green success box
            else:  # the bank rejected the details
                st.error(text)  # show a red error box

# ---------- Screen when a user is logged in ----------
else:  # someone is logged in
    account = bank.accounts[st.session_state["user"]]  # get the logged-in user's account object

    st.sidebar.write("Logged in as **" + account.username + "**")  # show the username in the sidebar
    st.sidebar.write(account.account_type + " account")  # show the account type in the sidebar
    if st.sidebar.button("Logout"):  # runs when the Logout button is clicked
        del st.session_state["user"]  # forget who was logged in
        st.rerun()  # refresh the page to show the login screen

    st.metric("Balance", account.balance)  # show the current balance in a large box

    deposit_tab, withdraw_tab, transfer_tab, history_tab = st.tabs(  # make four tabs
        ["Deposit", "Withdraw", "Transfer", "History"]  # names of the four tabs
    )  # end of the tabs

    with deposit_tab:  # everything below goes inside the Deposit tab
        amount = st.number_input("Amount", min_value=0.0, step=10.0, key="dep_amount")  # number box for the amount
        if st.button("Deposit"):  # runs when the Deposit button is clicked
            done(account.deposit(amount))  # deposit the money, then save and refresh

    with withdraw_tab:  # everything below goes inside the Withdraw tab
        amount = st.number_input("Amount", min_value=0.0, step=10.0, key="wd_amount")  # number box for the amount
        if st.button("Withdraw"):  # runs when the Withdraw button is clicked
            done(account.withdraw(amount))  # withdraw the money, then save and refresh

    with transfer_tab:  # everything below goes inside the Transfer tab
        receiver = st.text_input("Send to which username?", key="tr_user")  # text box for the receiver username
        amount = st.number_input("Amount", min_value=0.0, step=10.0, key="tr_amount")  # number box for the amount
        if st.button("Send"):  # runs when the Send button is clicked
            done(bank.transfer(account, receiver, amount))  # transfer the money, then save and refresh

    with history_tab:  # everything below goes inside the History tab
        if len(account.history) == 0:  # the user has no transactions
            st.info("No transactions yet.")  # show a blue information box
        for line in reversed(account.history):  # go through the history, newest first
            st.write("- " + line)  # show one transaction as a bullet line
