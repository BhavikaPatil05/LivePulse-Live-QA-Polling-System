import streamlit as st
from database.db import (
    get_session_by_code,
    add_question,
    get_questions_by_session,
    add_question_vote,
    has_participant_voted,
    get_polls_by_session,
    get_poll_options,
    submit_poll_vote,
    has_voted_poll,
    get_poll_results
)
from streamlit_autorefresh import st_autorefresh

# ==========================================
# PARTICIPANT DASHBOARD
# ==========================================

def show_participant_dashboard():
    st_autorefresh(
        interval=5000,
        limit=None,
        key="participant_auto_refresh"
    )

    st.caption("PARTICIPANT PORTAL")

    st.title("👥 Join an Event")

    st.write(
        "Join an interactive session and share your questions "
        "with the host."
    )

    st.divider()

    # ======================================
    # JOIN EVENT FORM
    # ======================================

    if "participant_session_id" not in st.session_state:

        st.subheader("🔑 Enter Event Details")

        with st.container(border=True):

            with st.form("join_event_form"):

                participant_name = st.text_input(
                    "Your Name",
                    placeholder="Enter your name"
                )

                event_code = st.text_input(
                    "Event Joining Code",
                    placeholder="Example: ABC123",
                    max_chars=6
                )

                submitted = st.form_submit_button(
                    "🚀 Join Event",
                    use_container_width=True
                )

                if submitted:

                    if not participant_name.strip():

                        st.error("Please enter your name.")

                    elif len(event_code.strip()) != 6:

                        st.error(
                            "Please enter a valid 6-character event code."
                        )

                    else:

                        session = get_session_by_code(
                            event_code.strip()
                        )

                        if session is None:

                            st.error(
                                "Invalid event code. Please check and try again."
                            )

                        else:

                            st.session_state["participant_session_id"] = (
                                session["id"]
                            )

                            st.session_state["participant_session_code"] = (
                                session["session_code"]
                            )

                            st.session_state["participant_event_name"] = (
                                session["event_name"]
                            )

                            st.session_state["participant_host_name"] = (
                                session["host_name"]
                            )

                            st.session_state["participant_name"] = (
                                participant_name.strip()
                            )

                            st.success("You joined the event successfully!")

                            st.rerun()

    # ======================================
    # PARTICIPANT EVENT PAGE
    # ======================================

    else:

        st.subheader("🎉 You Have Joined the Event!")

        with st.container(border=True):

            st.markdown(
                f"### {st.session_state['participant_event_name']}"
            )

            st.caption(
                f"Hosted by: {st.session_state['participant_host_name']}"
            )

            st.write(
                f"**Participant:** "
                f"{st.session_state['participant_name']}"
            )

            st.write(
                f"**Event Code:** "
                f"`{st.session_state['participant_session_code']}`"
            )

        st.write("")

        # ==================================
        # SUBMIT QUESTION
        # ==================================

        st.subheader("💬 Ask a Question")

        with st.container(border=True):

            with st.form("submit_question_form", clear_on_submit=True):

                question = st.text_area(
                    "Your Question",
                    placeholder="Type your question here...",
                    max_chars=500
                )

                submitted = st.form_submit_button(
                    "📨 Submit Question",
                    use_container_width=True
                )

                if submitted:

                    if not question.strip():

                        st.error("Please enter your question.")

                    else:

                        question_id = add_question(
                            st.session_state["participant_session_id"],
                            st.session_state["participant_name"],
                            question
                        )

                        if question_id is not None:

                            st.success(
                                "Your question was submitted successfully!"
                            )

                            st.rerun()

                        else:

                            st.error(
                                "Unable to submit your question. Please try again."
                            )

        # ==================================
        # DISPLAY QUESTIONS
        # ==================================

        
        # ==================================
        # LIVE QUESTIONS AND UPVOTING
        # ==================================

        st.divider()

        st.subheader("🔥 Live Audience Questions")

        st.caption(
            "Questions and votes update automatically every 5 seconds."
        )

        questions = get_questions_by_session(
            st.session_state["participant_session_id"]
        )

        if questions:

            for index, item in enumerate(questions, start=1):

                with st.container(border=True):

                    col1, col2 = st.columns([5, 1])

                    with col1:

                        st.markdown(
                            f"### Q{index}. {item['question']}"
                        )

                        st.caption(
                            f"Asked by {item['participant_name']}"
                        )

                    with col2:

                        st.metric(
                            "Votes",
                            item["total_votes"]
                        )

                    participant_name = st.session_state[
                        "participant_name"
                    ]

                    already_voted = has_participant_voted(
                        item["id"],
                        participant_name
                    )

                    if already_voted:

                        st.button(
                            "✓ Upvoted",
                            key=f"voted_{item['id']}",
                            disabled=True,
                            use_container_width=True
                        )

                    else:

                        if st.button(
                            "👍 Upvote",
                            key=f"upvote_{item['id']}",
                            use_container_width=True
                        ):

                            success = add_question_vote(
                                item["id"],
                                participant_name
                            )

                            if success:

                                st.toast(
                                    "Your vote was added successfully!"
                                )

                                st.rerun()

                            else:

                                st.warning(
                                    "You have already voted for this question."
                                )

        else:

            st.info(
                "No questions submitted yet. Be the first to ask!"
            )

        
        
        # ==================================
        # PARTICIPANT POLLING SECTION
        # ==================================

        st.divider()

        st.subheader("🗳️ Live Audience Polls")

        st.caption(
            "Participate in polls created by your event host."
        )

        polls = get_polls_by_session(
            st.session_state["participant_session_id"]
        )

        if not polls:

            st.info(
                "No polls are available yet. Please check again later."
            )

        else:

            for poll in polls:

                with st.container(border=True):

                    st.markdown(
                        f"### 📊 {poll['question']}"
                    )

                    options = get_poll_options(poll["id"])

                    participant_name = st.session_state[
                        "participant_name"
                    ]

                    already_voted = has_voted_poll(
                        poll["id"],
                        participant_name
                    )

                    if poll["is_active"] == 1 and not already_voted:

                        if options:

                            # Convert database rows into a
                            # normal dictionary mapping.
                            option_map = {
                                option["option_text"]: option["id"]
                                for option in options
                            }

                            with st.form(
                                f"poll_form_{poll['id']}"
                            ):

                                selected_option = st.radio(
                                    "Select your answer",
                                    list(option_map.keys()),
                                    key=f"poll_choice_{poll['id']}"
                                )

                                vote_button = st.form_submit_button(
                                    "🗳️ Submit Vote",
                                    use_container_width=True
                                )

                                if vote_button:

                                    selected_option_id = option_map[
                                        selected_option
                                    ]

                                    success = submit_poll_vote(
                                        poll["id"],
                                        participant_name,
                                        selected_option_id
                                    )

                                    if success:

                                        st.success(
                                            "Your vote was submitted successfully!"
                                        )

                                        st.rerun()

                                    else:

                                        st.warning(
                                            "Your vote could not be submitted. "
                                            "You may have already voted."
                                        )

                    elif already_voted:

                        st.success(
                            "✓ You have already voted in this poll."
                        )

                    else:

                        st.warning("This poll is closed.")

                    # DISPLAY POLL RESULTS

                    results = get_poll_results(poll["id"])

                    total_votes = sum(
                        item["total_votes"]
                        for item in results
                    )

                    if results:

                        st.markdown("#### 📈 Current Results")

                        for item in results:

                            votes = item["total_votes"]

                            percentage = (
                                votes / total_votes * 100
                                if total_votes > 0 else 0
                            )

                            st.write(
                                f"**{item['option_text']}** — "
                                f"{votes} votes ({percentage:.1f}%)"
                            )

                            st.progress(percentage / 100)

                        st.caption(
                            f"Total votes: {total_votes}"
                        )

        # ==================================
        # LEAVE EVENT
        # ==================================

        st.divider()

        if st.button("← Leave Event"):

            keys_to_remove = [
                "participant_session_id",
                "participant_session_code",
                "participant_event_name",
                "participant_host_name",
                "participant_name"
            ]

            for key in keys_to_remove:
                st.session_state.pop(key, None)

            st.rerun()
