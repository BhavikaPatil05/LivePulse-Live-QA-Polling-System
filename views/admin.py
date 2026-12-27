import streamlit as st
import pandas as pd
from database.db import (
    get_all_sessions,
    get_admin_statistics,
    get_all_question_reports,
    get_all_poll_vote_reports,
    get_event_participant_count,
)

# ==========================================
# ADMIN DASHBOARD STYLES
# ==========================================


def apply_admin_styles():

    st.markdown(
        """
    <style>

    /* ======================================
       DASHBOARD HEADER
    ====================================== */

    .admin-header {
        padding: 24px 26px;
        border-radius: 18px;
        background: linear-gradient(
            120deg,
            #172554,
            #312E81,
            #4C1D95
        );
        border: 1px solid #3B4B80;
        margin-bottom: 25px;
    }

    .admin-header h1 {
        color: #FFFFFF;
        font-size: 30px;
        font-weight: 800;
        margin: 0;
    }

    .admin-header p {
        color: #C7D2FE;
        font-size: 14px;
        margin-top: 9px;
        margin-bottom: 0;
    }

    .admin-label {
        color: #93A4BC;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 2px;
        margin-bottom: 8px;
    }

    /* ======================================
       STATISTICS GRID
    ====================================== */

    .stats-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 16px;
        margin: 18px 0 28px 0;
    }

    .stat-card {
        background: linear-gradient(
            145deg,
            #18243B,
            #111C30
        );
        border: 1px solid #334155;
        border-radius: 16px;
        padding: 19px 20px;
        min-height: 112px;
        transition: all 0.25s ease;
        box-shadow: 0 5px 18px rgba(0,0,0,0.15);
    }

    .stat-card:hover {
        transform: translateY(-4px);
        border-color: #647CEB;
        box-shadow: 0 9px 24px rgba(59,130,246,0.14);
    }

    .stat-top {
        display: flex;
        align-items: center;
        gap: 9px;
        margin-bottom: 12px;
    }

    .stat-icon {
        font-size: 19px;
    }

    .stat-label {
        color: #A7B4C8;
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 0.5px;
    }

    .stat-value {
        color: #F8FAFC;
        font-size: 29px;
        font-weight: 750;
        line-height: 1.2;
    }

    .stat-description {
        color: #7F91AA;
        font-size: 11px;
        margin-top: 5px;
    }

    /* ======================================
       SECTION HEADINGS
    ====================================== */

    .section-heading {
        color: #F1F5F9;
        font-size: 22px;
        font-weight: 750;
        margin-top: 10px;
        margin-bottom: 5px;
    }

    .section-description {
        color: #94A3B8;
        font-size: 13px;
        margin-bottom: 15px;
    }

    /* ======================================
       REPORT INFORMATION CARDS
    ====================================== */

    .report-banner {
        background: linear-gradient(
            110deg,
            #172554,
            #1E293B
        );
        border: 1px solid #334B70;
        border-radius: 13px;
        padding: 15px 18px;
        margin: 12px 0;
    }

    .report-banner strong {
        color: #E2E8F0;
        font-size: 14px;
    }

    .report-banner span {
        color: #94A3B8;
        font-size: 12px;
    }

    /* ======================================
       BUTTON STYLING
    ====================================== */

    div.stDownloadButton > button,
    div.stButton > button {
        border: 1px solid #5267D9;
        border-radius: 11px;
        background: linear-gradient(
            100deg,
            #3B82F6,
            #7654E8
        );
        color: white;
        font-weight: 650;
        padding: 11px 16px;
        transition: all 0.25s ease;
    }

    div.stDownloadButton > button:hover,
    div.stButton > button:hover {
        border-color: #A78BFA;
        background: linear-gradient(
            100deg,
            #2563EB,
            #7C3AED
        );
        color: white;
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(99,102,241,0.25);
    }

    /* ======================================
       DATAFRAME CONTAINER
    ====================================== */

    div[data-testid="stDataFrame"] {
        background: #111C30 !important;
        border: 1px solid #334155 !important;
        border-radius: 14px !important;
        padding: 5px !important;
        overflow: hidden !important;
        box-shadow: 0 5px 18px rgba(0,0,0,0.15);
    }

    div[data-testid="stDataFrame"] [data-testid="stElementToolbar"] {
        background: #17243B !important;
    }

    /* ======================================
       STATIC TABLE CONTAINER
    ====================================== */

    div[data-testid="stTable"] {
        background: #111C30 !important;
        border: 1px solid #334155 !important;
        border-radius: 14px !important;
        padding: 10px !important;
        overflow: hidden !important;
        box-shadow: 0 5px 18px rgba(0,0,0,0.15);
    }

    div[data-testid="stTable"] table {
        border-collapse: separate !important;
        border-spacing: 0 !important;
        width: 100% !important;
    }

    /* Center column headings */
    div[data-testid="stTable"] thead th {
        text-align: center !important;
        vertical-align: middle !important;

        background: linear-gradient(
            110deg,
            #1E3A8A,
            #4338CA,
            #6D28D9
        ) !important;

        font-size: 13px !important;
        font-weight: 800 !important;
        letter-spacing: 0.5px !important;
        padding: 7px !important;
        border-bottom: 2px solid #818CF8 !important;
    }

    div[data-testid="stTable"] thead th,
    div[data-testid="stTable"] thead th *,
    div[data-testid="stTable"] thead th p,
    div[data-testid="stTable"] thead th span {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        font-weight: 800 !important;
        text-align: center !important;
        opacity: 1 !important;
    }

    /* Center ALL table cell values */

    div[data-testid="stTable"] tbody td {
        text-align: center !important;
        vertical-align: middle !important;

        color: #E2E8F0 !important;
        font-size: 13px !important;
        padding: 12px !important;
        border-bottom: 1px solid #293A52 !important;

        background: #17243B !important;
    }

    /* Alternate row background */

    div[data-testid="stTable"] tbody tr:nth-child(even) td {
        background: #1B2A42 !important;
    }

    /* Table hover effect */

    div[data-testid="stTable"] tbody tr:hover td {
        background: #263B5B !important;
        color: #FFFFFF !important;
    }

    /* ======================================
       VOTING ANALYTICS CARDS
    ====================================== */

    .voting-analytics-grid {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 18px;
        margin: 18px 0 25px 0;
    }

    .voting-card {
        position: relative;
        overflow: hidden;
        padding: 23px;
        min-height: 155px;
        border-radius: 17px;
        border: 1px solid #334155;
        background: linear-gradient(
            145deg,
            #18243B,
            #111C30
        );
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.18);
        transition: all 0.3s ease;
    }

    .voting-card:hover {
        transform: translateY(-4px);
        border-color: #818CF8;
        box-shadow: 0 10px 28px rgba(79, 70, 229, 0.18);
    }

    .voting-card-blue {
        background: linear-gradient(
            135deg,
            #172554,
            #1E3A8A,
            #17243B
        );
        border-color: #3657A6;
    }

    .voting-card-purple {
        background: linear-gradient(
            135deg,
            #312E81,
            #581C87,
            #1E1B4B
        );
        border-color: #6845A5;
    }

    .voting-card-icon {
        font-size: 25px;
        margin-bottom: 12px;
    }

    .voting-card-label {
        color: #C7D2FE;
        font-size: 11px;
        font-weight: 750;
        letter-spacing: 1.5px;
        margin-bottom: 7px;
    }

    .voting-card-value {
        color: #FFFFFF;
        font-size: 34px;
        font-weight: 800;
        line-height: 1.2;
    }

    .voting-card-description {
        color: #CBD5E1;
        font-size: 12px;
        margin-top: 7px;
    }

    /* ======================================
       RESPONSIVE DESIGN
    ====================================== */

    @media (max-width: 800px) {

        .stats-grid {
            grid-template-columns: repeat(2, minmax(0, 1fr));
        }

    }

    @media (max-width: 650px) {

        .voting-analytics-grid {
            grid-template-columns: 1fr;
        }

    }

    @media (max-width: 480px) {

        .stats-grid {
            grid-template-columns: 1fr;
        }

        .admin-header h1 {
            font-size: 24px;
        }

    }

    </style>
    """,
        unsafe_allow_html=True,
    )


# ==========================================
# REUSABLE TABLE STYLING
# ==========================================


def style_report_table(df):

    return df.style.set_properties(
        **{
            "text-align": "center",
            "vertical-align": "middle",
            "color": "#E2E8F0",
            "background-color": "#17243B",
            "border": "1px solid #334155",
            "padding": "12px",
        }
    ).set_table_styles(
        [
            {
                "selector": "th",
                "props": [
                    ("text-align", "center"),
                    ("vertical-align", "middle"),
                    ("background-color", "#1E3A8A"),
                    ("color", "#FFFFFF"),
                    ("font-weight", "800"),
                    ("padding", "13px"),
                ],
            },
            {
                "selector": "td",
                "props": [("text-align", "center"), ("vertical-align", "middle")],
            },
        ]
    )


# ==========================================
# FORMAT TABLE COLUMN HEADINGS
# ==========================================


def format_table_columns(df):

    rename_columns = {}

    for column in df.columns:

        column_name = str(column)

        if column_name.lower() == "id":

            rename_columns[column] = "ID"

        elif column_name.lower() == "created_at":

            rename_columns[column] = "Created At"

        elif column_name.lower() == "session_code":

            rename_columns[column] = "Event Code"

        else:

            rename_columns[column] = column_name.replace("_", " ").title()

    return df.rename(columns=rename_columns)


# ==========================================
# FORMAT DATE AND TIME TO 12-HOUR CLOCK
# ==========================================


def format_datetime_columns(df):

    df = df.copy()

    created_at_column = next(
        (column for column in df.columns if str(column).lower() == "created_at"), None
    )

    if created_at_column is not None:

        df[created_at_column] = pd.to_datetime(
            df[created_at_column], errors="coerce"
        ).dt.strftime("%d-%m-%Y %I:%M %p")

    return df


# ==========================================
# SORT TABLE BY ID IN ASCENDING ORDER
# ==========================================


def sort_table_ascending(df):

    df = df.copy()

    id_column = next(
        (column for column in df.columns if str(column).lower() == "id"), None
    )

    if id_column is not None:

        df = df.sort_values(by=id_column, ascending=True)

    return df


# ==========================================
# STATISTICS CARD HTML
# ==========================================


def create_stat_card(icon, label, value, description):

    return f"""
    <div class="stat-card">

        <div class="stat-top">

            <span class="stat-icon">{icon}</span>

            <span class="stat-label">{label}</span>

        </div>

        <div class="stat-value">{value}</div>

        <div class="stat-description">
            {description}
        </div>

    </div>
    """


# ==========================================
# SECTION HEADING
# ==========================================


def show_section_heading(title, description):

    st.html(f"""
        <div class="section-heading">
            {title}
        </div>

        <div class="section-description">
            {description}
        </div>
    """)


# ==========================================
# ADMIN DASHBOARD
# ==========================================


def show_admin_dashboard():

    apply_admin_styles()

    # ======================================
    # DASHBOARD HEADER
    # ======================================

    st.html("""
        <div class="admin-header">

            <div class="admin-label">
                LIVEPULSE / PLATFORM MANAGEMENT
            </div>

            <h1>🛡️ Admin Dashboard</h1>

            <p>
                Monitor platform activity, track participants,
                analyze reports and manage your event data.
            </p>

        </div>
    """)

    # ======================================
    # PLATFORM STATISTICS
    # ======================================

    stats = get_admin_statistics()

    show_section_heading(
        "📊 Platform Overview", "A quick overview of your platform performance."
    )

    stat_cards = [
        ("📅", "TOTAL EVENTS", stats["total_events"], "Events created"),
        ("👥", "PARTICIPANTS", stats["total_participants"], "Total attendees"),
        ("💬", "QUESTIONS", stats["total_questions"], "Questions submitted"),
        (
            "👍",
            "QUESTION UPVOTES",
            stats["total_question_votes"],
            "Community engagement",
        ),
        ("📊", "TOTAL POLLS", stats["total_polls"], "Polls created"),
        ("🗳️", "POLL VOTES", stats["total_poll_votes"], "Votes recorded"),
    ]

    cards_html = '<div class="stats-grid">'

    for icon, label, value, description in stat_cards:

        cards_html += create_stat_card(icon, label, value, description)

    cards_html += "</div>"

    st.html(cards_html)

    st.divider()

    # ======================================
    # ALL CREATED EVENTS
    # ======================================

    show_section_heading(
        "🎯 Event Management", "View and monitor all events created on LivePulse."
    )

    sessions = [dict(session) for session in get_all_sessions()]

    if sessions:

        events_df = pd.DataFrame(sessions)

        event_columns = ["id", "event_name", "host_name", "session_code", "created_at"]

        events_df = events_df[event_columns]

        # Ascending order by ID
        events_df = sort_table_ascending(events_df)

        # Convert Created At to 12-hour format
        events_df = format_datetime_columns(events_df)

        # Format column headings
        events_df = format_table_columns(events_df)

        with st.container(border=True):

            st.table(style_report_table(events_df))

        # ==================================
        # EVENT-WISE PARTICIPANTS
        # ==================================

        show_section_heading(
            "👥 Event-wise Participants",
            "Check how many participants joined each event.",
        )

        event_stats = []

        for session in sessions:

            participant_count = get_event_participant_count(session["id"])

            event_stats.append(
                {
                    "event_name": session["event_name"],
                    "host_name": session["host_name"],
                    "session_code": session["session_code"],
                    "participants": participant_count,
                }
            )

        event_stats_df = pd.DataFrame(event_stats)

        event_stats_df = format_table_columns(event_stats_df)

        with st.container(border=True):

            st.table(style_report_table(event_stats_df))

    else:

        st.info("No events have been created yet.")

    st.divider()

    # ======================================
    # QUESTION REPORTS
    # ======================================

    show_section_heading(
        "💬 Question Reports", "Review questions submitted by event participants."
    )

    question_reports = [dict(row) for row in get_all_question_reports()]

    questions_df = pd.DataFrame(question_reports)

    if not questions_df.empty:

        # Sort by ID in ascending order
        questions_df = sort_table_ascending(questions_df)

        # Convert Created At to 12-hour format
        questions_df = format_datetime_columns(questions_df)

        # Format column headings
        questions_df = format_table_columns(questions_df)

        with st.container(border=True):

            st.table(style_report_table(questions_df))

    else:

        st.info("No questions are available.")

    st.divider()

    # ======================================
    # VOTING ANALYTICS
    # ======================================

    show_section_heading(
        "📊 Voting Analytics",
        "Explore poll engagement, voting activity and platform participation.",
    )

    poll_reports = [dict(row) for row in get_all_poll_vote_reports()]

    polls_df = pd.DataFrame(poll_reports)

    # ======================================
    # VOTING ANALYTICS SUMMARY CARDS
    # ======================================

    total_polls = stats["total_polls"]

    total_votes = stats["total_poll_votes"]

    st.html(f"""
        <div class="voting-analytics-grid">

            <div class="voting-card voting-card-blue">

                <div class="voting-card-icon">
                    📊
                </div>

                <div class="voting-card-label">
                    TOTAL POLLS
                </div>

                <div class="voting-card-value">
                    {total_polls}
                </div>

                <div class="voting-card-description">
                    Polls created on LivePulse
                </div>

            </div>

            <div class="voting-card voting-card-purple">

                <div class="voting-card-icon">
                    🗳️
                </div>

                <div class="voting-card-label">
                    TOTAL VOTES
                </div>

                <div class="voting-card-value">
                    {total_votes}
                </div>

                <div class="voting-card-description">
                    Responses submitted by participants
                </div>

            </div>

        </div>
    """)

    st.markdown("#### 📋 Detailed Voting Records")

    if not polls_df.empty:

        # Sort by ID in ascending order, if ID exists
        polls_df = sort_table_ascending(polls_df)

        # Convert Created At to 12-hour format
        polls_df = format_datetime_columns(polls_df)

        # Format column headings
        polls_df = format_table_columns(polls_df)

        st.caption(f"Showing {len(polls_df)} voting records from LivePulse events.")

        with st.container(border=True):

            st.table(style_report_table(polls_df))

    else:

        st.info(
            "🗳️ No poll votes are available yet. "
            "Create a poll and invite participants to vote."
        )

    st.divider()

    # ======================================
    # CSV EXPORT
    # ======================================

    show_section_heading(
        "📥 Export Reports", "Download reports for documentation and analysis."
    )

    col1, col2 = st.columns(2, gap="medium")

    with col1:

        if not questions_df.empty:

            question_csv = questions_df.to_csv(index=False).encode("utf-8-sig")

            st.download_button(
                label="📊  Download Questions Report",
                data=question_csv,
                file_name="livepulse_questions_report.csv",
                mime="text/csv",
                use_container_width=True,
                key="export_questions_button",
            )

        else:

            st.button(
                "📊  Questions Report Unavailable",
                disabled=True,
                use_container_width=True,
                key="export_questions_button",
            )

    with col2:

        if not polls_df.empty:

            poll_csv = polls_df.to_csv(index=False).encode("utf-8-sig")

            st.download_button(
                label="🗳️  Download Poll Results",
                data=poll_csv,
                file_name="livepulse_poll_voting_report.csv",
                mime="text/csv",
                use_container_width=True,
                key="export_poll_button",
            )

        else:

            st.button(
                "🗳️  Poll Report Unavailable",
                disabled=True,
                use_container_width=True,
                key="export_poll_button",
            )

    # ======================================
    # REFRESH DASHBOARD
    # ======================================

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        if st.button(
            "🔄 Refresh Admin Dashboard",
            use_container_width=True,
            key="refresh_admin_dashboard",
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
            padding: 18px 0 5px 0;
            line-height: 2.0;
        ">

            ✦ LivePulse | Admin Management Panel
            <br>
            © 2026 Bhavika Manish Patil All rights reserved.

        </div>
    """)
