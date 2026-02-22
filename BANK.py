import streamlit as st
import json
from pathlib import Path
import random
import string

# ---------------------------
# Bank Backend
# ---------------------------

class Bank:
    database = "data.json"
    data = []

    # Load data
    if Path(database).exists():
        with open(database) as fs:
            data = json.loads(fs.read())
    else:
        data = []

    @classmethod
    def update(cls):
        with open(cls.database, "w") as fs:
            fs.write(json.dumps(cls.data))

    @staticmethod
    def generateAcc():
        digits = random.choices(string.digits, k=4)
        alpha = random.choices(string.ascii_letters, k=4)
        acc = digits + alpha
        random.shuffle(acc)
        return "".join(acc)

    @classmethod
    def find_user(cls, account, pin):
        return [i for i in cls.data if i["account"] == account and i["pin"] == pin]


# ---------------------------
# Streamlit UI
# ---------------------------

st.set_page_config(page_title="🏦 Aapna Bank", layout="centered")

st.markdown(
    """
    <h1 style='text-align: center; color: #2E86C1;'>
        🏦 Aapna Bank
    </h1>
    <h4 style='text-align: center; color: gray;'>
        Your Trusted Digital Banking Partner
    </h4>
    """,
    unsafe_allow_html=True
)

menu = st.sidebar.selectbox(
    "Choose Operation",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "View Details",
        "Update Details",
        "Delete Account",
    ],
)

# ---------------------------
# Create Account
# ---------------------------

if menu == "Create Account":
    st.subheader("🆕 Create New Account")

    with st.form("create_form"):
        name = st.text_input("Full Name")
        age = st.number_input("Age", min_value=0)
        phone = st.text_input("Phone Number")
        email = st.text_input("Email")
        pin = st.text_input("4 Digit PIN", type="password")

        submit = st.form_submit_button("Create Account")

        if submit:
            if age >= 18 and len(pin) == 4 and len(phone) == 10:
                info = {
                    "name": name,
                    "age": age,
                    "phoneNumber": int(phone),
                    "email": email,
                    "pin": int(pin),
                    "account": Bank.generateAcc(),
                    "balance": 0,
                }

                Bank.data.append(info)
                Bank.update()

                st.success("✅ Account Created Successfully!")
                st.info(f"Your Account Number: {info['account']}")
            else:
                st.error("❌ Invalid Details! Please check age, phone & PIN.")


# ---------------------------
# Deposit Money
# ---------------------------

elif menu == "Deposit Money":
    st.subheader("💰 Deposit Money")

    account = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=0)

    if st.button("Deposit"):
        user = Bank.find_user(account, int(pin)) if pin else []

        if not user:
            st.error("User Not Found ❌")
        elif amount <= 0:
            st.warning("Invalid Amount ⚠️")
        else:
            user[0]["balance"] += amount
            Bank.update()
            st.success("Amount Deposited Successfully ✅")


# ---------------------------
# Withdraw Money
# ---------------------------

elif menu == "Withdraw Money":
    st.subheader("💸 Withdraw Money")

    account = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=0)

    if st.button("Withdraw"):
        user = Bank.find_user(account, int(pin)) if pin else []

        if not user:
            st.error("User Not Found ❌")
        elif user[0]["balance"] < amount:
            st.error("Insufficient Funds ❌")
        else:
            user[0]["balance"] -= amount
            Bank.update()
            st.success("Withdrawal Successful ✅")


# ---------------------------
# View Details
# ---------------------------

elif menu == "View Details":
    st.subheader("📄 Account Details")

    account = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("View"):
        user = Bank.find_user(account, int(pin)) if pin else []

        if not user:
            st.error("User Not Found ❌")
        else:
            st.success("Account Found ✅")
            st.write("### 👤 User Information")
            st.write(f"Name: {user[0]['name']}")
            st.write(f"Age: {user[0]['age']}")
            st.write(f"Phone: {user[0]['phoneNumber']}")
            st.write(f"Email: {user[0]['email']}")
            st.write(f"Balance: ₹{user[0]['balance']}")


# ---------------------------
# Update Details
# ---------------------------

elif menu == "Update Details":
    st.subheader("✏️ Update Account Details")

    account = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Load Account"):
        user = Bank.find_user(account, int(pin)) if pin else []

        if not user:
            st.error("User Not Found ❌")
        else:
            st.success("Account Loaded ✅")

            name = st.text_input("New Name", user[0]["name"])
            email = st.text_input("New Email", user[0]["email"])
            phone = st.text_input("New Phone", str(user[0]["phoneNumber"]))
            new_pin = st.text_input("New PIN", type="password")

            if st.button("Update"):
                user[0]["name"] = name
                user[0]["email"] = email
                user[0]["phoneNumber"] = int(phone)
                if new_pin:
                    user[0]["pin"] = int(new_pin)

                Bank.update()
                st.success("Details Updated Successfully ✅")


# ---------------------------
# Delete Account
# ---------------------------

elif menu == "Delete Account":
    st.subheader("🗑️ Delete Account")

    account = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):
        user = Bank.find_user(account, int(pin)) if pin else []

        if not user:
            st.error("User Not Found ❌")
        else:
            Bank.data.remove(user[0])
            Bank.update()
            st.success("Account Deleted Successfully ✅")