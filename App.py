import streamlit as st
from bank_backend import Bank

st.set_page_config(page_title="Simple Bank")
st.title("Simple Bank")

bank = Bank()

if "msg" in st.session_state:
    ok, text = st.session_state.pop("msg")
    if ok:
        st.success(text)
    else:
        st.error(text)


def done(result):
    st.session_state["msg"] = result
    if result[0]:
        bank.save()
    st.rerun()


if "user" not in st.session_state or st.session_state["user"] not in bank.accounts:
    login_tab, create_tab = st.tabs(["Login", "Create account"])

    with login_tab:
        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", key="login_pass")
        if st.button("Login"):
            account = bank.login(username, password)
            if account is None:
                st.error("Wrong username or password.")
            else:
                st.session_state["user"] = account.username
                st.rerun()

    with create_tab:
        age = st.number_input("Age", min_value=0, max_value=120, step=1, key="new_age")
        account_type = st.radio(
            "Account type",
            ["Current", "Savings"],
            captions=["Withdraw all your money", "Must keep minimum balance of 100"],
        )
        new_user = st.text_input("Choose a username", key="new_user")
        new_pass = st.text_input("Choose a password", type="password", key="new_pass")
        if st.button("Create account"):
            ok, text = bank.create_account(new_user, new_pass, int(age), account_type)
            if ok:
                st.success(text)
            else:
                st.error(text)

else:
    account = bank.accounts[st.session_state["user"]]

    st.sidebar.write("Logged in as **" + account.username + "**")
    st.sidebar.write(account.account_type + " account")
    if st.sidebar.button("Logout"):
        del st.session_state["user"]
        st.rerun()

    st.metric("Balance", account.balance)

    deposit_tab, withdraw_tab, transfer_tab, history_tab = st.tabs(
        ["Deposit", "Withdraw", "Transfer", "History"]
    )

    with deposit_tab:
        amount = st.number_input("Amount", min_value=0.0, step=10.0, key="dep_amount")
        if st.button("Deposit"):
            done(account.deposit(amount))

    with withdraw_tab:
        amount = st.number_input("Amount", min_value=0.0, step=10.0, key="wd_amount")
        if st.button("Withdraw"):
            done(account.withdraw(amount))

    with transfer_tab:
        receiver = st.text_input("Send to which username?", key="tr_user")
        amount = st.number_input("Amount", min_value=0.0, step=10.0, key="tr_amount")
        if st.button("Send"):
            done(bank.transfer(account, receiver, amount))

    with history_tab:
        if len(account.history) == 0:
            st.info("No transactions yet.")
        for line in reversed(account.history):
            st.write("- " + line)
