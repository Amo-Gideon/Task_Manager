from argon2 import PasswordHasher
from argon2.exceptions import VerificationError

password_hasher = PasswordHasher()

def hash_password(password):
    return password_hasher.hash(password)

def verify_password(hashed_password, submitted_password):
    try:
        password_hasher.verify(hashed_password, submitted_password)
        return True
    except VerificationError:
        return False