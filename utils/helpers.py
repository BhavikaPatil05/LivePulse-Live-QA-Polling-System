import secrets
import string

def generate_session_code():

    characters = (
        string.ascii_uppercase +
        string.digits
    )

    session_code = ''.join(
        secrets.choice(characters)
        for _ in range(6)
    )

    return session_code
