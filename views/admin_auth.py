import streamlit as st
import hmac


def admin_login():

    # Initialize authentication state
    if "admin_authenticated" not in st.session_state:
        st.session_state.admin_authenticated = False

    # Already logged in
    if st.session_state.admin_authenticated:
        return True

    st.markdown(
        """
        <div style="
            max-width: 450px;
            margin: 50px auto 20px auto;
            padding: 25px;
            border-radius: 18px;
            background: linear-gradient(135deg,#172554,#312E81,#4C1D95);
            border: 1px solid #5267D9;
            text-align: center;
        ">
            <div style="font-size:42px;">🛡️</div>
            <h2 style="color:white;margin-bottom:8px;">
                Admin Login
            </h2>
            <p style="color:#C7D2FE;">
                Sign in to access the LivePulse Admin Dashboard
            </p>
        </div>
    """,
        unsafe_allow_html=True,
    )

    # Read credentials from Streamlit secrets
    try:
        admin_username = st.secrets["admin_username"]
        admin_password = st.secrets["admin_password"]

    except Exception:
        st.error(
            "Admin credentials are not configured. "
            "Please configure .streamlit/secrets.toml."
        )
        return False

    with st.form("admin_login_form"):

        username = st.text_input("Admin Username", placeholder="Enter admin username")

        password = st.text_input(
            "Admin Password", type="password", placeholder="Enter admin password"
        )

        login_button = st.form_submit_button(
            "🔐 Login to Admin Dashboard", use_container_width=True
        )

        if login_button:

            username_valid = hmac.compare_digest(username, admin_username)

            password_valid = hmac.compare_digest(password, admin_password)

            if username_valid and password_valid:

                st.session_state.admin_authenticated = True

                st.success("Admin login successful!")

                st.rerun()

            else:

                st.error("Invalid username or password. Please try again.")

    return False

def admin_logout():

    st.session_state.admin_authenticated = False

    st.success("Admin logged out successfully.")

    st.rerun()
