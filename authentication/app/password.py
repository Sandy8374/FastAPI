from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

# Create password hasher object
password_hasher = PasswordHasher()


# Hash password
def hash_password(password: str):

    hashed_password = password_hasher.hash(password)

    return hashed_password


# Verify password
def verify_password(plain_password: str, hashed_password: str):

    try:
        password_hasher.verify(hashed_password, plain_password)
        return True

    except VerifyMismatchError:
        return False