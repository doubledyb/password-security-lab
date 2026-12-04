from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

a = PasswordHasher()

def hash_password(login_password: str) -> str:
    return a.hash(login_password)

def verify_password(stored_hash: str, password: str) -> bool:

    try:
        a.verify(stored_hash, password)
        return True
    
    except VerifyMismatchError:
        return False

