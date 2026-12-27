import streamlit as st
import pandas as pd
import html
from streamlit_autorefresh import st_autorefresh
from database.db import (
    get_all_sessions,
    create_poll,
    get_polls_by_session,
    get_poll_results,
    close_poll,
    get_event_statistics,
)

# ==========================================
# LIVE RESULTS DASHBOARD STYLES
# ==========================================


def apply_results_styles():

    st.markdown(
        """
    <style>

    /* Main dashboard heading */
    .results-header {
        background: linear-gradient(
            120deg,
            #172554,
            #312E81,
            #4C1D95
        );
        border: 1px solid #3B4B80;
        border-radius: 18px;
        padding: 25px;
        margin-bottom: 22px;
    }

    .results-header h1 {
        color: #FFFFFF;
        font-size: 30px;
        font-weight: 800;
        margin: 0;
    }

    .results-header p {
        color: #C7D2FE;
        font-size: 14px;
        margin-top: 9px;
        margin-bottom: 0;
    }

    .results-label {
        color: #A5B4FC;
        font-size: 11px;
        font-weight: 750;
        letter-spacing: 2px;
        margin-bottom: 9px;
    }

    /* Section headings */
    .results-section-title {
        color: #F1F5F9;
        font-size: 21px;
        font-weight: 750;
        margin-top: 10px;
        margin-bottom: 5px;
    }

    .results-section-description {
        color: #94A3B8;
        font-size: 13px;
        margin-bottom: 15px;
    }

    /* Poll card */
    .poll-card-header {
        background: linear-gradient(
            110deg,
            #172554,
            #1E293B
        );
        border: 1px solid #334B70;
        border-radius: 13px;
        padding: 12px 15px;
        margin-bottom: 15px;
    }

    .poll-card-label {
        color: #93C5FD;
        font-size: 10px;
        font-weight: 750;
        letter-spacing: 1.5px;
        margin-bottom: 5px;
    }

    .poll-card-question {
        color: #F8FAFC;
        font-size: 18px;
        font-weight: 750;
        line-height: 1.5;
    }

    /* Close Poll button */
    div[class*="st-key-close_poll_"] button {
        background: linear-gradient(
            110deg,
            #991B1B,
            #DC2626,
            #EF4444
        ) !important;

        color: #FFFFFF !important;
        border: 1px solid #F87171 !important;
        border-radius: 13px !important;

        min-height: 54px !important;
        padding: 12px 20px !important;

        font-size: 15px !important;
        font-weight: 800 !important;
        letter-spacing: 0.6px !important;

        box-shadow:
            0 5px 16px rgba(239, 68, 68, 0.25) !important;

        transition: all 0.25s ease !important;
    }

    div[class*="st-key-close_poll_"] button:hover {
        background: linear-gradient(
            110deg,
            #B91C1C,
            #EF4444,
            #F87171
        ) !important;

        border-color: #FCA5A5 !important;
        color: #FFFFFF !important;

        transform: translateY(-3px) !important;

        box-shadow:
            0 10px 25px rgba(239, 68, 68, 0.35) !important;
    }

    div[class*="st-key-close_poll_"] button p {
        color: #FFFFFF !important;
        font-weight: 800 !important;
    }

    /* Confirmation button */
    div[class*="st-key-confirm_close_"] button {
        background: linear-gradient(
            110deg,
            #B91C1C,
            #EF4444
        ) !important;

        color: white !important;
        border: 1px solid #F87171 !important;
        border-radius: 11px !important;
        font-weight: 750 !important;
    }

    /* Cancel button */
    div[class*="st-key-cancel_close_"] button {
        background: #263449 !important;
        color: #E2E8F0 !important;
        border: 1px solid #475569 !important;
        border-radius: 11px !important;
        font-weight: 700 !important;
    }

    /* Create Poll button */
    div.stFormSubmitButton > button {
        background: linear-gradient(
            110deg,
            #2563EB,
            #6366F1,
            #9333EA
        ) !important;

        color: white !important;
        border: 1px solid #818CF8 !important;
        border-radius: 12px !important;
        font-weight: 750 !important;
        min-height: 48px !important;
    }

    /* Progress bar */
    div[data-testid="stProgressBar"] > div {
        background: #293A52 !important;
        border-radius: 20px !important;
    }

    div[data-testid="stProgressBar"] > div > div {
        background: linear-gradient(
            90deg,
            #3B82F6,
            #8B5CF6
        ) !important;
        border-radius: 20px !important;
    }

    /* Metric cards */
    div[data-testid="stMetric"] {
        background: linear-gradient(
            145deg,
            #18243B,
            #111C30
        );
        border: 1px solid #334155;
        border-radius: 13px;
        padding: 14px;
    }

    div[data-testid="stMetricLabel"] {
        color: #A7B4C8 !important;
        font-size: 12px !important;
    }

    div[data-testid="stMetricValue"] {
        color: #F8FAFC !important;
        font-weight: 750 !important;
    }

    /* Responsive */
    @media (max-width: 600px) {
        .results-header h1 {
            font-size: 24px;
        }

        .poll-card-question {
            font-size: 16px;
        }
    }

    .voting-analytics-card {
        background: linear-gradient(145deg, #111E33, #17243B);
        border: 1px solid #334967;
        border-radius: 17px;
        padding: 23px;
        margin: 14px 0 22px 0;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.18);
    }

    .analytics-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 12px;
        flex-wrap: wrap;
        margin-bottom: 24px;
    }

    .analytics-title {
        color: #F8FAFC;
        font-size: 19px;
        font-weight: 800;
    }

    .analytics-subtitle {
        color: #94A3B8;
        font-size: 12px;
        margin-top: 5px;
    }

    .analytics-total {
        background: rgba(59, 130, 246, 0.13);
        border: 1px solid #365B91;
        border-radius: 12px;
        padding: 10px 17px;
        text-align: center;
    }

    .analytics-total-label {
        color: #93C5FD;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 1px;
    }

    .analytics-total-value {
        color: #FFFFFF;
        font-size: 25px;
        font-weight: 800;
        margin-top: 3px;
    }

    .analytics-option {
        margin-bottom: 21px;
    }

    .analytics-option:last-child {
        margin-bottom: 0;
    }

    .analytics-option-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 12px;
        margin-bottom: 10px;
    }

    .analytics-option-name {
        color: #E2E8F0;
        font-size: 14px;
        font-weight: 700;
        overflow-wrap: anywhere;
    }

    .analytics-option-percent {
        color: #A5B4FC;
        font-size: 14px;
        font-weight: 800;
        white-space: nowrap;
    }

    .analytics-track {
        height: 12px;
        width: 100%;
        background: #26364E;
        border-radius: 20px;
        overflow: hidden;
    }

    .analytics-fill {
        height: 100%;
        border-radius: 20px;
        transition: width 0.5s ease;
    }

    .analytics-option-footer {
        display: flex;
        justify-content: space-between;
        margin-top: 8px;
        color: #94A3B8;
        font-size: 11px;
    }

    /* Breakdown section */

    .breakdown-heading {
        color: #F1F5F9;
        font-size: 19px;
        font-weight: 800;
        margin: 24px 0 13px 0;
    }

    .breakdown-card {
        background: #111C2E;
        border: 1px solid #2F4058;
        border-radius: 13px;
        padding: 15px 17px;
        margin-bottom: 11px;
        transition: all 0.25s ease;
    }

    .breakdown-card:hover {
        border-color: #647CEB;
        background: #17243B;
        transform: translateY(-2px);
    }

    .breakdown-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 10px;
        margin-bottom: 11px;
    }

    .breakdown-name {
        color: #E2E8F0;
        font-size: 14px;
        font-weight: 700;
        overflow-wrap: anywhere;
    }

    .breakdown-percent {
        color: #C4B5FD;
        font-size: 15px;
        font-weight: 800;
        white-space: nowrap;
    }

    .breakdown-bottom {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-top: 9px;
        color: #94A3B8;
        font-size: 12px;
    }

    .breakdown-track {
        height: 7px;
        width: 100%;
        background: #29384E;
        border-radius: 20px;
        overflow: hidden;
    }

    .breakdown-fill {
        height: 100%;
        border-radius: 20px;
    }

    @media (max-width: 600px) {
        .voting-analytics-card {
            padding: 16px;
        }
    }

        .analytics-title,
        .breakdown-heading {
            font-size: 17px;
        }
    }

    </style>
    """,
        unsafe_allow_html=True,
    )


# ==========================================
# REUSABLE SECTION HEADING
# ==========================================


def show_results_heading(title, description):

    st.html(f"""
        <div class="results-section-title">
            {title}
        </div>

        <div class="results-section-description">
            {description}
        </div>
    """)


# ==========================================
# HOST RESULTS DASHBOARD
# ==========================================


def show_results_dashboard():

    apply_results_styles()

    st_autorefresh(interval=5000, limit=None, key="host_results_auto_refresh")

    # ======================================
    # DASHBOARD HEADER
    # ======================================

    st.html("""
        <div class="results-header">

            <div class="results-label">
                LIVEPULSE / EVENT ANALYTICS
            </div>

            <h1>📊 Live Results Dashboard</h1>

            <p>
                Monitor audience engagement, manage polls
                and analyze live voting results.
            </p>

        </div>
    """)

    # ======================================
    # SELECT EVENT
    # ======================================

    sessions = [dict(session) for session in get_all_sessions()]

    if not sessions:

        st.info(
            "No events available. Create an event first " "from the Host Dashboard."
        )

        return

    show_results_heading(
        "🎯 Select Your Event", "Choose an event to monitor its performance and polls."
    )

    selected_session = st.selectbox(
        "Choose an event",
        sessions,
        format_func=lambda session: (
            f"{session['event_name']} " f"({session['session_code']})"
        ),
        key="results_selected_event",
    )

    session_id = selected_session["id"]

    st.caption(
        f"👤 Hosted by {selected_session['host_name']} "
        f"  •  🔑 Event Code: {selected_session['session_code']}"
    )

    st.divider()

    # ======================================
    # EVENT STATISTICS
    # ======================================

    show_results_heading(
        "📈 Event Overview", "Track participant engagement and audience activity."
    )

    stats = get_event_statistics(session_id)

    col1, col2, col3 = st.columns(3)

    col1.metric("💬 Total Questions", stats["total_questions"])

    col2.metric("👍 Question Upvotes", stats["total_votes"])

    col3.metric("👥 Question Contributors", stats["total_participants"])

    st.divider()

    # ======================================
    # CREATE NEW POLL
    # ======================================

    show_results_heading(
        "➕ Create a New Poll", "Create a question and add options for your audience."
    )

    with st.container(border=True):

        with st.form("create_poll_form", clear_on_submit=True):

            st.markdown("### 📝 Poll Information")

            poll_question = st.text_input(
                "Poll Question",
                placeholder="Example: Which programming language do you prefer?",
            )

            st.markdown("##### Poll Options")

            option1 = st.text_input("Option 1", placeholder="Python")

            option2 = st.text_input("Option 2", placeholder="Java")

            option3 = st.text_input("Option 3 (Optional)", placeholder="JavaScript")

            option4 = st.text_input("Option 4 (Optional)", placeholder="C++")

            create_poll_button = st.form_submit_button(
                "🚀 Create Poll", use_container_width=True
            )

            if create_poll_button:

                options = [
                    option1.strip(),
                    option2.strip(),
                    option3.strip(),
                    option4.strip(),
                ]

                valid_options = [option for option in options if option]

                if not poll_question.strip():

                    st.error("Please enter a poll question.")

                elif len(valid_options) < 2:

                    st.error("Please enter at least two poll options.")

                elif len(set(option.casefold() for option in valid_options)) != len(
                    valid_options
                ):

                    st.error("Please enter different poll options.")

                else:

                    poll_id = create_poll(
                        session_id, poll_question.strip(), valid_options
                    )

                    if poll_id is not None:

                        st.success("Poll created successfully!")

                        st.rerun()

                    else:

                        st.error("Unable to create the poll. Please try again.")

    st.divider()

    # ======================================
    # POLL RESULTS
    # ======================================

    show_results_heading(
        "📊 Poll Results", "Monitor voting activity and manage your active polls."
    )

    polls = get_polls_by_session(session_id)

    if not polls:

        st.info("No polls created for this event yet.")

    else:

        for poll in polls:

            poll_id = poll["id"]

            is_active = poll["is_active"] == 1

            confirm_key = f"confirm_close_poll_{poll_id}"

            # ==================================
            # INDIVIDUAL POLL CARD
            # ==================================

            with st.container(border=True):

                st.html(f"""
                    <div class="poll-card-header">

                        <div class="poll-card-label">
                            LIVEPULSE / POLL REPORT
                        </div>

                        <div class="poll-card-question">
                            📌 {poll['question']}
                        </div>

                    </div>
                """)

                # Poll status

                if is_active:

                    st.success("🟢 Poll is Active — Accepting Votes")

                else:

                    st.warning("🔒 Poll Closed — Voting Stopped")

                # Get poll results

                results = get_poll_results(poll_id)

                total_votes = sum(result["total_votes"] for result in results)

                # Total votes

                st.metric("🗳️ Total Poll Votes", total_votes)

                # ==================================
                # PROFESSIONAL VOTING ANALYTICS
                # ==================================

                if results:

                    # Professional color palette
                    chart_colors = [
                        "#3B82F6",
                        "#8B5CF6",
                        "#06B6D4",
                        "#EC4899",
                        "#F59E0B",
                        "#10B981",
                    ]

                    analytics_html = ""

                    breakdown_html = ""

                    for index, result in enumerate(results):

                        option_name = html.escape(str(result["option_text"]))

                        votes = int(result["total_votes"])

                        percentage = (
                            (votes / total_votes) * 100 if total_votes > 0 else 0
                        )

                        color = chart_colors[index % len(chart_colors)]

                        # Voting analytics bar
                        analytics_html += f"""
                            <div class="analytics-option">

                                <div class="analytics-option-top">

                                    <div class="analytics-option-name">
                                        {option_name}
                                    </div>

                                    <div class="analytics-option-percent">
                                        {percentage:.1f}%
                                    </div>

                                </div>

                                <div class="analytics-track">

                                    <div class="analytics-fill"
                                        style="
                                            width: {percentage:.1f}%;
                                            background: {color};
                                        ">
                                    </div>

                                </div>

                                <div class="analytics-option-footer">

                                    <span>Voting response</span>

                                    <span>{votes} votes</span>

                                </div>

                            </div>
                        """

                        # Detailed breakdown card
                        breakdown_html += f"""
                            <div class="breakdown-card">

                                <div class="breakdown-top">

                                    <div class="breakdown-name">
                                        {option_name}
                                    </div>

                                    <div class="breakdown-percent">
                                        {percentage:.1f}%
                                    </div>

                                </div>

                                <div class="breakdown-track">

                                    <div class="breakdown-fill"
                                        style="
                                            width: {percentage:.1f}%;
                                            background: {color};
                                        ">
                                    </div>

                                </div>

                                <div class="breakdown-bottom">

                                    <span>🗳️ {votes} votes</span>

                                    <span>
                                        {percentage:.1f}% of total votes
                                    </span>

                                </div>

                            </div>
                        """

                    # Voting Analytics panel
                    st.html(f"""

                        <div class="voting-analytics-card">

                            <div class="analytics-top">

                                <div>

                                    <div class="analytics-title">
                                        📊 Voting Analytics
                                    </div>

                                    <div class="analytics-subtitle">
                                        Real-time audience voting performance
                                    </div>

                                </div>

                                <div class="analytics-total">

                                    <div class="analytics-total-label">
                                        TOTAL VOTES
                                    </div>

                                    <div class="analytics-total-value">
                                        {total_votes}
                                    </div>

                                </div>

                            </div>

                            {analytics_html}

                        </div>

                    """)

                else:

                    st.info("No voting activity recorded for this poll yet.")

                # ==================================
                # CLOSE POLL ACTION
                # ==================================

                if is_active:

                    st.divider()

                    st.markdown("#### 🔐 Poll Management")

                    st.caption(
                        "Closing this poll will stop participants "
                        "from submitting new votes."
                    )

                    # First click: show confirmation

                    if not st.session_state.get(confirm_key, False):

                        if st.button(
                            "🔒  CLOSE THIS POLL",
                            use_container_width=True,
                            key=f"close_poll_{poll_id}",
                        ):

                            st.session_state[confirm_key] = True
                            st.rerun()

                    else:

                        st.warning(
                            "⚠️ Are you sure you want to close this poll? "
                            "Participants will no longer be able to vote."
                        )

                        confirm_col, cancel_col = st.columns(2)

                        with confirm_col:

                            if st.button(
                                "✓ Yes, Close Poll",
                                use_container_width=True,
                                key=f"confirm_close_{poll_id}",
                            ):

                                close_poll(poll_id)

                                st.session_state[confirm_key] = False

                                st.success("Poll closed successfully!")

                                st.rerun()

                        with cancel_col:

                            if st.button(
                                "✕ Cancel",
                                use_container_width=True,
                                key=f"cancel_close_{poll_id}",
                            ):

                                st.session_state[confirm_key] = False
                                st.rerun()

                else:

                    st.caption("✓ This poll has been closed.")

    # ======================================
    # REFRESH BUTTON
    # ======================================

    st.divider()

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        if st.button(
            "🔄 Refresh Results",
            use_container_width=True,
            type="primary",
            key="refresh_results_button",
        ):
            st.rerun()

    # ======================================
    # FOOTER
    # ======================================

    st.html("""
        <div style="
            text-align: center;
            color: #64748B;
            font-size: 12px;
            padding: 20px 0 5px 0;
            line-height: 2.0;
        ">
            ✦ LivePulse | Host Analytics Dashboard
            <br>
            © 2026 Bhavika Manish Patil All rights reserved.
        </div>
    """)
