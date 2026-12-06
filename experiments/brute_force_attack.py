from __future__ import annotations
from itertools import product
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from pathlib import Path
import hashlib
import string
import time 
import csv

project_root = Path(__file__).parent.parent
result_file = project_root / "results" / "brute_force_attack.csv"

ph = PasswordHasher()
seconds_per_year = 60 * 60 * 24 * 365.25

def make_row(mode: str, algorithm: str, charset_name: str, charset_size: int, length: int, gps: float, worst_time_sec: float) -> dict:
    return {
        "Mode": mode,
        "Algorithm": algorithm,
        "Charset": charset_name,
        "Charset size": charset_size,
        "Password length": length,
        "Search space": charset_size ** length,
        "Speed (guesses/sec)": round(gps, 2),
        "Worst-case time (sec)": round(worst_time_sec, 6),
        "Average time (sec)": round(worst_time_sec / 2, 6),
        "Worst-case time (years)": round(worst_time_sec / seconds_per_year, 6),
    }

def run_real_bruteforce_argon2(hashed_password: str, charset: str, length: int) -> tuple[str|None, int, float, float]:

    found = None
    attempts = 0

    start = time.perf_counter()
    for combo in product(charset, repeat=length):
        attempts += 1

        candidate = "".join(combo)

        try:

            if ph.verify(hashed_password, candidate):

                found = candidate
                break

        except VerifyMismatchError:

            continue

    end = time.perf_counter()
    
    elapsed = end - start
    safe_elapsed = elapsed if elapsed > 0 else 1e-9 
    guesses_per_sec = attempts / safe_elapsed
    
    return (found, attempts, elapsed, guesses_per_sec)


def run_real_bruteforce_sha256(hashed_password: str, charset: str, length: int) -> tuple[str|None, int, float, float]:

    found = None
    attempts = 0

    start = time.perf_counter()
    for combo in product(charset, repeat=length):
        attempts += 1

        candidate = "".join(combo)
        password_hash = hashlib.sha256(candidate.encode()).hexdigest()

        if password_hash == hashed_password:

            found = candidate
            break

    end = time.perf_counter()

    elapsed = end - start
    safe_elapsed = elapsed if elapsed > 0 else 1e-9 
    guesses_per_sec = attempts / safe_elapsed
    
    return (found, attempts, elapsed, guesses_per_sec)

result_rows = []

argon_hash = ph.hash("99")
found, attempts, argon_elapsed, argon_gps = run_real_bruteforce_argon2(argon_hash, string.digits, 2)
print(f"Argon2 -> found={found}, attempts={attempts}, time={argon_elapsed:.3f}s, speed={argon_gps:.2f} guesses/sec")

sha_hash = hashlib.sha256("zzzz".encode()).hexdigest()
found, attempts, sha_elapsed, sha_gps = run_real_bruteforce_sha256(sha_hash, string.ascii_lowercase, 4)
print(f"SHA-256 -> found={found}, attempts={attempts}, time={sha_elapsed:.4f}s, speed={sha_gps:.0f} guesses/sec")

charsets = {
    "digits": string.digits,
    "lowercase": string.ascii_lowercase,                                        
    "lowercase+digits": string.ascii_lowercase + string.digits,                 
    "full_printable": string.ascii_letters + string.digits + string.punctuation
}
lengths = [2, 4, 6, 8, 10, 12]

result_rows.append(make_row("measured", "Argon2", "digits", len(string.digits), 2, argon_gps, argon_elapsed))
result_rows.append(make_row("measured", "SHA-256", "lowercase", len(string.ascii_lowercase), 4, sha_gps, sha_elapsed))

for algo_name, gps in [('SHA-256', sha_gps), ("Argon2", argon_gps)]:

    for charset_name, charset in charsets.items():
    
        charset_size = len(charset)
    
        for length in lengths:
       
            worst_time_sec = (charset_size ** length) / gps
            result_rows.append(
                make_row("estimated", algo_name, charset_name, charset_size, length, gps, worst_time_sec)
            )

result_file.parent.mkdir(parents = True, exist_ok = True)
fieldnames = list(result_rows[0].keys())

with open(result_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(result_rows)

