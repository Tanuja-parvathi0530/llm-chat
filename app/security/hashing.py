import bcrypt


def hash_password(password: str) -> str:
    # bcrypt uses at most 72 bytes
    return bcrypt.hashpw(password.encode()[:72], bcrypt.gensalt()).decode()
