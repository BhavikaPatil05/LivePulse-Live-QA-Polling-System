import streamlit as st
from pathlib import Path
from views.admin_auth import admin_login, admin_logout
from views.participant import show_participant_dashboard
from views.results import show_results_dashboard
from views.admin import show_admin_dashboard
from views.host import show_host_dashboard
from database.db import create_tables

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LivePulse | Q&A and Polling",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==========================================
# LOAD CUSTOM CSS
# ==========================================


def load_css():

    base_dir = Path(__file__).parent
    css_file = base_dir / "assets" / "style.css"

    if css_file.exists():

        css = css_file.read_text(encoding="utf-8")

        st.markdown(f"<style>\n{css}\n</style>", unsafe_allow_html=True)

    else:
        st.warning("assets/style.css file not found.")


load_css()

# ==========================================
# DATABASE INITIALIZATION
# ==========================================

create_tables()

# ==========================================
# NAVIGATION CALLBACK
# ==========================================


def go_to_host_dashboard():

    st.session_state["navigation"] = "Host Dashboard"


# ==========================================
# PROFESSIONAL LIVEPULSE SIDEBAR
# ==========================================

with st.sidebar:

    # ==========================================
    # LIVEPULSE BRANDING
    # ==========================================

    st.html("""
        <div style="padding: 0px 10px;">

            <h1 style="
                font-size: 20px;
                font-weight: 600;
                background: linear-gradient(90deg,#60A5FA,#A78BFA);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin: 0;
            ">
                ✦ LivePulse
            </h1>

            <p style="
                color: #94A3B8;
                font-size: 11px;
                letter-spacing: 2px;
                margin-top: 5px;
            ">
                LIVE Q&A AND POLLING
            </p>

        </div>
    """)

    st.divider()

    # ==========================================
    # MAIN MENU HEADING
    # ==========================================

    st.markdown(
        "<p style='color:#94A3B8;font-size:12px;"
        "font-weight:600;letter-spacing:1.0px;'>MAIN MENU</p>",
        unsafe_allow_html=True,
    )

    # ==========================================
    # NAVIGATION OPTIONS
    # ==========================================

    menu_options = [
        "Home",
        "Host Dashboard",
        "Join Event",
        "Live Results",
        "Admin Dashboard",
    ]

    # Initialize navigation state
    if "navigation" not in st.session_state:
        st.session_state["navigation"] = "Home"

    # Validate navigation state

    if st.session_state["navigation"] not in menu_options:
        st.session_state["navigation"] = "Home"

    # ==========================================
    # SCROLLABLE MAIN MENU CONTAINER
    # ==========================================

    with st.container(key="main_menu_scroll"):

        menu = st.radio(
            "Navigation", menu_options, key="navigation", label_visibility="collapsed"
        )

    # ==========================================
    # SIDEBAR DIVIDER
    # ==========================================

    st.divider()

# ==========================================
# HOME PAGE
# ==========================================

if menu == "Home":

    st.caption("YOUR EVENT MANAGEMENT PLATFORM")

    st.title("Welcome to LivePulse 👋")

    st.write(
        "Create interactive events, connect with your audience "
        "and make every discussion more engaging."
    )

    st.write("")

    # ==========================================
    # FEATURE CARDS
    # ==========================================

    col1, col2, col3 = st.columns(3)

    # HOST EVENTS

    with col1:

        with st.container(border=True):

            st.markdown("## 🎤")

            st.subheader("Host Events")

            st.write("Create interactive events and " "manage your audience sessions.")

    # LIVE Q&A

    with col2:

        with st.container(border=True):

            st.markdown("## 💬")

            st.subheader("Live Q&A")

            st.write("Allow participants to submit " "questions and upvote them.")

    # LIVE POLLS

    with col3:

        with st.container(border=True):

            st.markdown("## 📊")

            st.subheader("Live Polls")

            st.write("Collect audience opinions and " "display voting results.")

    st.write("")
    st.write("")

    # ==========================================
    # GETTING STARTED SECTION
    # ==========================================

    with st.container(border=True):

        st.subheader("🚀 Get Started")

        st.write(
            "Start by creating an event. Share the generated "
            "event code with participants so they can join "
            "your interactive session."
        )

        st.button(
            "🚀 Create Your First Event",
            key="create_first_event",
            on_click=go_to_host_dashboard,
            use_container_width=True,
        )

# ==========================================
# HOST DASHBOARD
# ==========================================

elif menu == "Host Dashboard":

    show_host_dashboard()

# ==========================================
# JOIN EVENT
# ==========================================

elif menu == "Join Event":

    show_participant_dashboard()

# ==========================================
# LIVE RESULTS
# ==========================================

elif menu == "Live Results":

    show_results_dashboard()

# ==========================================
# ADMIN DASHBOARD
# ==========================================

elif menu == "Admin Dashboard":

    if admin_login():

        with st.container(key="admin_logout_area"):

            col1, col2 = st.columns([5, 1])

            with col2:
                if st.button(
                    "Logout",
                    key="admin_logout_button",
                    type="primary",
                    use_container_width=True
                ):
                    admin_logout()
                    st.rerun()

        show_admin_dashboard()
