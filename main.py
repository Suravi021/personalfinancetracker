import streamlit as st

st.set_page_config(page_title="Login", page_icon="🔐", layout="centered")

# ---------- CSS ----------
st.markdown("""
<style>
/* Page background */
.stApp {
    background: linear-gradient(135deg,
        rgb(19, 36, 64),
    );
    font-family: 'Segoe UI', sans-serif;
}

/* Center card */
.login-card {
    background-color: rgba(22, 71, 106, 0.95);
    padding: 2.5rem;
    border-radius: 16px;
    max-width: 420px;
    margin: auto;
    margin-top: 8vh;
    box-shadow: 0 10px 40px rgba(0,0,0,0.3);
}

/* Title */
.login-title {
    text-align: center;
    font-size: 2rem;
    font-weight: 700;
    color: rgb(253, 181, 206);
    margin-bottom: 1.5rem;
}

/* Inputs */
input {
    background-color: rgb(19, 36, 64) !important;
    color: white !important;
    border-radius: 10px !important;
    border: 1px solid rgb(59, 151, 151) !important;
}

/* Login button */
.stButton > button {
    background: linear-gradient(135deg,
        rgb(253, 181, 206),
        rgb(59, 151, 151)
    );
    color: rgb(19, 36, 64);
    font-weight: 700;
    border-radius: 12px;
    padding: 0.6rem 1.2rem;
    width: 100%;
    border: none;
    margin-top: 1rem;
    transition: 0.3s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(0,0,0,0.3);
}

/* Footer text */
.footer {
    text-align: center;
    margin-top: 1rem;
    color: rgb(59, 151, 151);
    font-size: 0.9rem;
}
</style>
""", unsafe_allow_html=True)

# ---------- UI ----------
st.markdown('<div class="login-card">', unsafe_allow_html=True)
st.markdown('<div class="login-title">Welcome Back 👋</div>', unsafe_allow_html=True)

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    if username == "admin" and password == "admin":
        st.success("Login successful 🎉")
    else:
        st.error("Invalid username or password ❌")

st.markdown('<div class="footer">✨ Powered by Streamlit</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)
