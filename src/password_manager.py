from pathlib import Path
import json
from hashing import hash_password, verify_password

project_root = Path(__file__).parent.parent
users_file = project_root / "data" / "users.json"
passwords_file = project_root / "data" / "passwords.txt"

def load_users() -> dict[str, str]:
    try: 
        with open(users_file, 'r') as file:
            users = json.load(file)

        return users

    except FileNotFoundError:
        users = {}

        return users

def save_users(users) -> None:

    with open(users_file, 'w') as file:
        json.dump(users, file)
        

def load_weak_passwords() -> set[str]:

    weak_passwords = set()

    try: 
        with open(passwords_file, 'r') as file:
            for line in file:
                weak_passwords.add(line.strip().lower())

        return weak_passwords

    except FileNotFoundError:

        return weak_passwords

def validate_password(password: str) -> tuple[bool, str]:

    weak_passwords = load_weak_passwords()

    if (not password.strip()): return False, "Password cannot be empty"
    if len(password) < 8: return False, "at least 8 characters"
    if (password.lower()) in weak_passwords: return False, "Weak password"

    return True, "Ok"


def register_user(username: str, password: str) -> tuple[bool, str]:

    username = username.strip()
    users = load_users()

    if not username: return False, "Username is empty"
    if username in users: return False, "This username is taken"

    is_valid, msg = validate_password(password)

    if not is_valid: return False, msg

    users[username] = hash_password(password)
    save_users(users)

    return True, "Successful"

def authenticate_user(username: str, password: str) -> tuple[bool, str]:

    username = username.strip()
    users = load_users()

    if username not in users: return False, "Wrong login or password"

    stored_hash = users[username]

    if verify_password(stored_hash, password): return True, "Welcome"

    return False, "Wrong login or password"