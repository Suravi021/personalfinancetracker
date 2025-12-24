import sqlite3

conn = sqlite3.connect("finance.db")
cur = conn.cursor()

# 🔴 IMPORTANT: Disable foreign keys temporarily
cur.execute("PRAGMA foreign_keys = OFF;")

# 🔥 Drop all existing tables (if they exist)
cur.executescript("""
DROP TABLE IF EXISTS User;
DROP TABLE IF EXISTS Bank;
DROP TABLE IF EXISTS Account;
DROP TABLE IF EXISTS Transactions;
DROP TABLE IF EXISTS Loan;
DROP TABLE IF EXISTS CreditCard;
DROP TABLE IF EXISTS PFS_History;
""")

# 🟢 Re-enable foreign keys
cur.execute("PRAGMA foreign_keys = ON;")

# 🧱 Create fresh tables
cur.executescript("""
CREATE TABLE User (
    UserId INTEGER PRIMARY KEY AUTOINCREMENT,
    Email TEXT UNIQUE NOT NULL,
    DoB DATE,
    Salary REAL,
    Occupation TEXT,
    Fname TEXT,
    Lname TEXT,
    Password BLOB NOT NULL
);

CREATE TABLE Bank (
    BankId INTEGER PRIMARY KEY AUTOINCREMENT,
    BankName TEXT NOT NULL
);

CREATE TABLE Account (
    AccountId INTEGER PRIMARY KEY AUTOINCREMENT,
    AccountType TEXT,
    AccountAmount REAL,
    BankId INTEGER,
    UserId INTEGER,
    FOREIGN KEY(BankId) REFERENCES Bank(BankId),
    FOREIGN KEY(UserId) REFERENCES User(UserId)
);

CREATE TABLE CreditCard (
    CreditId INTEGER PRIMARY KEY AUTOINCREMENT,
    CreditPoints INTEGER,
    DateOfIssue DATE,
    UserId INTEGER,
    BankId INTEGER,
    FOREIGN KEY(UserId) REFERENCES User(UserId),
    FOREIGN KEY(BankId) REFERENCES Bank(BankId)
);

CREATE TABLE Transactions (
    TransactionId INTEGER PRIMARY KEY AUTOINCREMENT,
    T_Mode TEXT,
    T_Amount REAL,
    T_timestamp DATETIME,
    AccountId INTEGER,
    FOREIGN KEY(AccountId) REFERENCES Account(AccountId)
);

CREATE TABLE Loan (
    LoanId INTEGER PRIMARY KEY AUTOINCREMENT,
    Time_of_creation_loan DATE,
    Interest_loan REAL,
    Paid_loan REAL,
    Type_loan TEXT,
    Amount_taken_loan REAL,
    Bank_id INTEGER,
    UserId INTEGER,
    FOREIGN KEY(Bank_id) REFERENCES Bank(BankId),
    FOREIGN KEY(UserId) REFERENCES User(UserId)
);

CREATE TABLE PFS_History (
    PFSId INTEGER PRIMARY KEY AUTOINCREMENT,
    UserId INTEGER,
    Score REAL,
    Month TEXT,
    FOREIGN KEY(UserId) REFERENCES User(UserId)
);
""")

conn.commit()
conn.close()

print("✅ All tables dropped and recreated successfully.")
