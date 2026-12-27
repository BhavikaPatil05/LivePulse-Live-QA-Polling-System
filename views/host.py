from requests import session
import streamlit as st
import pandas as pd
from database.db import create_session, get_all_sessions, session_code_exists
from utils.helpers import generate_session_code

# ==========================================
# HOST DASHBOARD
# ==========================================


def show_host_dashboard():

    # PAGE HEADER

    st.caption("EVENT MANAGEMENT CENTER")

    st.title("🎤 Host Dashboard")

    st.write("Create, manage and monitor your interactive events.")

    st.divider()

    # GET ALL EVENTS

    sessions = get_all_sessions()

    total_events = len(sessions)

    # DASHBOARD METRICS

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(label="📅 Total Events", value=total_events)

    with col2:
        st.metric(label="🟢 Platform Status", value="Active")

    with col3:
        st.metric(label="⚡ Event Code", value="6 Characters")

    st.write("")

    # ======================================
    # CREATE NEW EVENT
    # ======================================

    st.subheader("✨ Create New Event")

    st.write("Enter your event details to create a new interactive session.")

    with st.container(border=True):

        with st.form("create_event_form", clear_on_submit=True):

            st.markdown("### Event Information")

            host_name = st.text_input("Host Name", placeholder="Enter your full name")

            event_name = st.text_input(
                "Event Name", placeholder="Example: Python Programming Workshop"
            )

            st.write("")

            submitted = st.form_submit_button(
                "🚀 Create Event", use_container_width=True
            )

            if submitted:

                if not host_name.strip():

                    st.error("Please enter the host name.")

                elif not event_name.strip():

                    st.error("Please enter the event name.")

                else:

                    session_code = None

                    # GENERATE UNIQUE EVENT CODE

                    for _ in range(10):

                        candidate = generate_session_code()

                        if not session_code_exists(candidate):

                            session_code = candidate
                            break

                    if session_code is None:

                        st.error(
                            "Unable to generate a unique event code. "
                            "Please try again."
                        )

                    else:

                        session_id = create_session(
                            session_code, event_name.strip(), host_name.strip()
                        )

                        if session_id is not None:

                            st.session_state["created_session_code"] = session_code

                            st.session_state["created_event_name"] = event_name.strip()

                            st.session_state["created_host_name"] = host_name.strip()

                            st.success("Your event has been created successfully!")

                            st.rerun()

                        else:

                            st.error("Event creation failed. Please try again.")

    # ======================================
    # CREATED EVENT DETAILS
    # ======================================

    if "created_session_code" in st.session_state:

        st.write("")

        st.subheader("🎉 Your Event is Ready!")

        with st.container(border=True):

            st.success("Event successfully created!")

            st.markdown(f"### {st.session_state['created_event_name']}")

            st.caption(f"Hosted by {st.session_state['created_host_name']}")

            st.write("")

            st.markdown("##### YOUR EVENT JOINING CODE")

            st.code(st.session_state["created_session_code"], language=None)

            st.info("Share this code with participants so they can join your event.")

            st.caption("Participants can use this code on the Join Event page.")

    # ======================================
    # RECENT EVENTS
    # ======================================

    st.write("")
    st.divider()

    st.subheader("📋 Recent Events")

    st.write("View all the events created on your platform.")

    sessions = get_all_sessions()

    if sessions:

        for index, session in enumerate(sessions):

            with st.container(border=True):

                col1, col2 = st.columns([3, 1])

                with col1:

                    st.markdown(f"### 🎯 {session['event_name']}")

                    st.caption(f"Host: {session['host_name']}")

                    created_time = pd.to_datetime(
                        session["created_at"], errors="coerce"
                    )

                    if pd.notna(created_time):
                        formatted_time = created_time.strftime("%d-%m-%Y %I:%M %p")
                    else:
                        formatted_time = session["created_at"]

                    st.caption(f"Created: {formatted_time}")

                with col2:

                    st.markdown("##### EVENT CODE")

                    st.code(session["session_code"], language=None)

    else:

        st.info("No events available yet. Create your first event above.")

    # ======================================
    # FOOTER
    # ======================================

    st.write("")
    st.caption("LivePulse | Manage your events with confidence.")
