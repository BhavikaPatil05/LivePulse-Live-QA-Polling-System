import sqlite3
import os

# ==========================================
# DATABASE CONFIGURATION
# ==========================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_NAME = os.path.join(BASE_DIR, "database", "live_qa.db")


# ==========================================
# DATABASE CONNECTION
# ==========================================


def get_connection():

    conn = sqlite3.connect(DB_NAME, check_same_thread=False)

    conn.row_factory = sqlite3.Row

    conn.execute("PRAGMA foreign_keys = ON")

    return conn


# ==========================================
# CREATE DATABASE TABLES
# ==========================================


def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    # 1. Sessions Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_code TEXT UNIQUE NOT NULL,
            event_name TEXT NOT NULL,
            host_name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 2. Questions Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER NOT NULL,
            participant_name TEXT NOT NULL,
            question TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(session_id)
                REFERENCES sessions(id)
                ON DELETE CASCADE
        )
    """)

    # 3. Question Votes Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS question_votes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question_id INTEGER NOT NULL,
            participant_name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(question_id, participant_name),
            FOREIGN KEY(question_id)
                REFERENCES questions(id)
                ON DELETE CASCADE
        )
    """)

    # 4. Polls Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS polls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER NOT NULL,
            question TEXT NOT NULL,
            is_active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(session_id)
                REFERENCES sessions(id)
                ON DELETE CASCADE
        )
    """)

    # 5. Poll Options Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS poll_options (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            poll_id INTEGER NOT NULL,
            option_text TEXT NOT NULL,
            FOREIGN KEY(poll_id)
                REFERENCES polls(id)
                ON DELETE CASCADE
        )
    """)

    # 6. Poll Votes Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS poll_votes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            poll_id INTEGER NOT NULL,
            participant_name TEXT NOT NULL,
            option_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(poll_id, participant_name),
            FOREIGN KEY(poll_id)
                REFERENCES polls(id)
                ON DELETE CASCADE,
            FOREIGN KEY(option_id)
                REFERENCES poll_options(id)
                ON DELETE CASCADE
        )
    """)

    conn.commit()
    conn.close()

    print("All database tables created successfully!")


# ==========================================
# TEST DATABASE CONNECTION
# ==========================================

if __name__ == "__main__":

    create_tables()

    print("Database location:", DB_NAME)


def session_code_exists(session_code):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id
        FROM sessions
        WHERE session_code = ?
        """,
        (session_code,),
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None


def create_session(session_code, event_name, host_name):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO sessions
            (session_code, event_name, host_name)
            VALUES (?, ?, ?)
            """,
            (session_code, event_name, host_name),
        )

        conn.commit()

        session_id = cursor.lastrowid

        return session_id

    except sqlite3.IntegrityError:

        return None

    finally:

        conn.close()


def get_all_sessions():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM sessions
        ORDER BY id DESC
        """)

    sessions = cursor.fetchall()

    conn.close()

    return sessions


# ==========================================
# PARTICIPANT DATABASE FUNCTIONS
# ==========================================


def get_session_by_code(session_code):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM sessions
        WHERE session_code = ?
        """,
        (session_code.upper().strip(),),
    )

    session = cursor.fetchone()
    conn.close()

    return session


def add_question(session_id, participant_name, question):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO questions
            (session_id, participant_name, question)
            VALUES (?, ?, ?)
            """,
            (session_id, participant_name.strip(), question.strip()),
        )

        conn.commit()

        return cursor.lastrowid

    except sqlite3.Error:
        return None

    finally:
        conn.close()


def get_questions_by_session(session_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            q.id,
            q.participant_name,
            q.question,
            q.created_at,
        COUNT(v.id) AS total_votes
        FROM questions q
        LEFT JOIN question_votes v
            ON q.id = v.question_id
        WHERE q.session_id = ?
        GROUP BY
            q.id,
            q.participant_name,
            q.question,
            q.created_at
        ORDER BY total_votes DESC, q.created_at DESC
        """,
        (session_id,),
    )

    questions = cursor.fetchall()
    conn.close()

    return questions


# ==========================================
# QUESTION UPVOTING FUNCTIONS
# ==========================================


def add_question_vote(question_id, participant_name):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO question_votes
            (question_id, participant_name)
            VALUES (?, ?)
            """,
            (question_id, participant_name.strip()),
        )

        conn.commit()

        return True

    except sqlite3.IntegrityError:
        return False

    except sqlite3.Error:
        return False

    finally:
        conn.close()


def has_participant_voted(question_id, participant_name):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id
        FROM question_votes
        WHERE question_id = ?
        AND participant_name = ?
        """,
        (question_id, participant_name.strip()),
    )

    result = cursor.fetchone()
    conn.close()

    return result is not None


# ==========================================
# POLL CREATION FUNCTIONS
# ==========================================


def create_poll(session_id, question, options):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO polls (session_id, question, is_active)
            VALUES (?, ?, 1)
            """,
            (session_id, question.strip()),
        )

        poll_id = cursor.lastrowid

        for option in options:

            if option.strip():

                cursor.execute(
                    """
                    INSERT INTO poll_options (poll_id, option_text)
                    VALUES (?, ?)
                    """,
                    (poll_id, option.strip()),
                )

        conn.commit()

        return poll_id

    except sqlite3.Error:

        conn.rollback()
        return None

    finally:

        conn.close()


# ==========================================
# GET POLLS FOR AN EVENT
# ==========================================


def get_polls_by_session(session_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM polls
        WHERE session_id = ?
        ORDER BY id DESC
        """,
        (session_id,),
    )

    polls = cursor.fetchall()
    conn.close()

    return polls


# ==========================================
# GET POLL OPTIONS
# ==========================================


def get_poll_options(poll_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM poll_options
        WHERE poll_id = ?
        ORDER BY id
        """,
        (poll_id,),
    )

    options = cursor.fetchall()
    conn.close()

    return options


# ==========================================
# SUBMIT POLL VOTE
# ==========================================


def submit_poll_vote(poll_id, participant_name, option_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        # Verify that the poll is active and the option
        # belongs to that poll.

        cursor.execute(
            """
            SELECT id
            FROM polls
            WHERE id = ? AND is_active = 1
            """,
            (poll_id,),
        )

        active_poll = cursor.fetchone()

        if active_poll is None:
            return False

        cursor.execute(
            """
            SELECT id
            FROM poll_options
            WHERE id = ? AND poll_id = ?
            """,
            (option_id, poll_id),
        )

        valid_option = cursor.fetchone()

        if valid_option is None:
            return False

        cursor.execute(
            """
            INSERT INTO poll_votes
            (poll_id, participant_name, option_id)
            VALUES (?, ?, ?)
            """,
            (poll_id, participant_name.strip(), option_id),
        )

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    except sqlite3.Error:

        return False

    finally:

        conn.close()


# ==========================================
# CHECK PARTICIPANT POLL VOTE
# ==========================================


def has_voted_poll(poll_id, participant_name):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id
        FROM poll_votes
        WHERE poll_id = ?
        AND participant_name = ?
        """,
        (poll_id, participant_name.strip()),
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None


# ==========================================
# GET POLL RESULTS
# ==========================================


def get_poll_results(poll_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            po.id AS option_id,
            po.option_text,
            COUNT(pv.id) AS total_votes
        FROM poll_options po
        LEFT JOIN poll_votes pv
            ON po.id = pv.option_id
            AND pv.poll_id = po.poll_id
        WHERE po.poll_id = ?
        GROUP BY po.id, po.option_text
        ORDER BY po.id
        """,
        (poll_id,),
    )

    results = cursor.fetchall()

    conn.close()

    return results


# ==========================================
# CLOSE POLL
# ==========================================


def close_poll(poll_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE polls
        SET is_active = 0
        WHERE id = ?
        """,
        (poll_id,),
    )

    conn.commit()
    conn.close()


# ==========================================
# GET EVENT QUESTION STATISTICS
# ==========================================


def get_event_statistics(session_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT COUNT(*) AS total_questions
        FROM questions
        WHERE session_id = ?
        """,
        (session_id,),
    )

    question_count = cursor.fetchone()["total_questions"]

    cursor.execute(
        """
        SELECT COUNT(*) AS total_votes
        FROM question_votes qv
        INNER JOIN questions q
            ON q.id = qv.question_id
        WHERE q.session_id = ?
        """,
        (session_id,),
    )

    vote_count = cursor.fetchone()["total_votes"]

    cursor.execute(
        """
        SELECT COUNT(DISTINCT participant_name) AS total_participants
        FROM questions
        WHERE session_id = ?
        """,
        (session_id,),
    )

    participant_count = cursor.fetchone()["total_participants"]

    conn.close()

    return {
        "total_questions": question_count,
        "total_votes": vote_count,
        "total_participants": participant_count,
    }


# ==========================================
# ADMIN DASHBOARD STATISTICS
# ==========================================


def get_admin_statistics():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM sessions")
    total_events = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM questions")
    total_questions = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM question_votes")
    total_question_votes = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM polls")
    total_polls = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM poll_votes")
    total_poll_votes = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM (
            SELECT participant_name FROM questions
            UNION
            SELECT participant_name FROM poll_votes
        )
    """)

    total_participants = cursor.fetchone()[0]

    conn.close()

    return {
        "total_events": total_events,
        "total_questions": total_questions,
        "total_question_votes": total_question_votes,
        "total_polls": total_polls,
        "total_poll_votes": total_poll_votes,
        "total_participants": total_participants,
    }


# ==========================================
# ADMIN: GET ALL QUESTION REPORTS
# ==========================================


def get_all_question_reports():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            s.event_name,
            s.session_code,
            q.participant_name,
            q.question,
            q.created_at,
            COUNT(qv.id) AS total_upvotes
        FROM questions q
        INNER JOIN sessions s
            ON s.id = q.session_id
        LEFT JOIN question_votes qv
            ON q.id = qv.question_id
        GROUP BY
            q.id,
            s.event_name,
            s.session_code,
            q.participant_name,
            q.question,
            q.created_at
        ORDER BY q.created_at DESC
    """)

    reports = cursor.fetchall()
    conn.close()

    return reports


# ==========================================
# ADMIN: GET ALL POLL VOTING REPORTS
# ==========================================


def get_all_poll_vote_reports():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            s.event_name,
            s.session_code,
            p.question AS poll_question,
            po.option_text AS selected_option,
            pv.participant_name,
            pv.created_at
        FROM poll_votes pv
        INNER JOIN polls p
            ON p.id = pv.poll_id
        INNER JOIN poll_options po
            ON po.id = pv.option_id
        INNER JOIN sessions s
            ON s.id = p.session_id
        ORDER BY pv.created_at DESC
    """)

    reports = cursor.fetchall()
    conn.close()

    return reports


# ==========================================
# ADMIN: GET EVENT PARTICIPANT STATISTICS
# ==========================================


def get_event_participant_count(session_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM (
            SELECT q.participant_name
            FROM questions q
            WHERE q.session_id = ?

            UNION

            SELECT pv.participant_name
            FROM poll_votes pv
            INNER JOIN polls p
                ON p.id = pv.poll_id
            WHERE p.session_id = ?
        )
    """,
        (session_id, session_id),
    )

    count = cursor.fetchone()[0]

    conn.close()

    return count
