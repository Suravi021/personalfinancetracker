import streamlit as st
import pandas as pd
import sqlite3
from db import authenticate, create_user, validate_password
from pfs import compute_pfs
import datetime

conn = sqlite3.connect("finance.db", check_same_thread=False)

st.set_page_config(page_title="Personal Finance Score", layout="wide")

if "user_id" not in st.session_state:
    st.session_state.user_id = None

st.title("💰 Personal Finance Score System")

# ---------- AUTH ----------
if st.session_state.user_id is None:
    tab1, tab2 = st.tabs(["Login", "Register"])

    # -------- LOGIN --------
    with tab1:
        email = st.text_input("Email", key="login_email")
        password = st.text_input("Password", type="password", key="login_password")

        if st.button("Login"):
            result = authenticate(email, password)

            if result == "NO_USER":
                st.error("❌ User not found. Please register first.")
                st.info("👉 Go to the Register tab to create an account.")

            elif result == "WRONG_PASSWORD":
                st.error("🔑 Incorrect password. Please try again.")

            else:
                st.session_state.user_id = result
                st.success("✅ Logged in successfully!")
                st.rerun()

    # -------- REGISTER --------
    with tab2:
        fname = st.text_input("First Name", key="reg_fname")
        lname = st.text_input("Last Name", key="reg_lname")
        email = st.text_input("Email", key="reg_email")
        password = st.text_input("Password", type="password", key="reg_password")
        salary = st.number_input("Monthly Salary", 0.0, key="reg_salary")
        occupation = st.text_input("Occupation", key="reg_occupation")
        dob = st.date_input("Date of Birth", min_value=datetime.date(1950, 1, 1), max_value=datetime.date.today(), key="reg_dob")

        if st.button("Register"):
            valid, message = validate_password(password)

            if not valid:
                st.error(message)

            elif not fname or not lname:
                st.error("Name cannot be empty")

            elif salary <= 0:
                st.error("Salary must be greater than zero")

            else:
                try:
                    create_user((email, dob, salary, occupation, fname, lname, password))
                    st.success("Account created! Login now.")
                except Exception:
                    st.error("Email already exists. Try logging in.")

# ---------- DASHBOARD ----------
else:
    st.sidebar.success("Logged In")
    page = st.sidebar.radio("Navigation", ["Upload Transactions", "Dashboard"])

    if page == "Upload Transactions":
        st.subheader("📤 Upload Transactions (CSV)")
        file = st.file_uploader("Upload CSV", type=["csv"])

        if file:
            df = pd.read_csv(file)
            df.to_sql("Transactions", conn, if_exists="append", index=False)
            st.success("Transactions uploaded successfully!")

    if page == "Dashboard":
        st.subheader("📊 Financial Dashboard")

        expenses = pd.read_sql("""
            SELECT SUM(T_Amount) as total FROM Transactions
        """, conn).iloc[0,0] or 0

        income = pd.read_sql("""
            SELECT Salary FROM User WHERE UserId=?
        """, conn, params=(st.session_state.user_id,)).iloc[0,0]

        debt = pd.read_sql("""
            SELECT SUM(Amount_taken_loan - Paid_loan) FROM Loan WHERE UserId=?
        """, conn, params=(st.session_state.user_id,)).iloc[0,0] or 0

        savings = max(income - expenses, 0)
        investments = st.number_input("Monthly Investments", 0.0)
        emergency = st.number_input("Emergency Fund Amount", 0.0)

        score = compute_pfs(income, expenses, savings, debt, investments, emergency)

        st.metric("💯 Personal Finance Score", score)

        if score < 50:
            st.error("High expenses or debt detected. Focus on savings.")
        elif score < 75:
            st.warning("Moderate financial health. Improve consistency.")
        else:
            st.success("Excellent financial discipline!")

        st.bar_chart({
            "Income": income,
            "Expenses": expenses,
            "Savings": savings
        })
