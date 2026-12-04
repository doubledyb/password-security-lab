from __future__ import annotations
from pathlib import Path
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
import time
import hashlib
import csv

project_root = Path(__file__).parent.parent
passwords_file = project_root / "data" / "passwords.txt"
result_file = project_root / "results" / "dictionary_attack.csv"


a = PasswordHasher()

with open(passwords_file, 'r') as file:
    passwords = [el.strip() for el in file if el.strip()]

scenarios = [
            ('Beginning', passwords[0]),
            ("End", passwords[-1]),
            ('Not Found', 'Secret_password')
]

assert 'Secret_password' not in passwords, "Warning"

results_rows = []

def attack_argon2(stored_hash: str, passwords: list[str]) -> tuple[str|None, int, float]:
    found_argon2_password = None

    attemps = 0

    start = time.perf_counter()
    for password in passwords:
            attemps += 1
            try:
    
                a.verify(stored_hash, password)
    
                found_argon2_password = password
                
                break
    
            except VerifyMismatchError:
    
                continue

    end = time.perf_counter()
    
    return found_argon2_password, attemps, end - start
        

def attack_sha_256(stored_hash: str, passwords: list[str]) -> tuple[str |None, int, float]:
    found_sha256_password = None

    attemps = 0

    start = time.perf_counter()
    for password in passwords:
        attemps += 1
        candidate_password = hashlib.sha256(password.encode()).hexdigest()

        if candidate_password== stored_hash:
            found_sha256_password = password
            break

    end = time.perf_counter()
    return found_sha256_password, attemps, end - start

for scenario_name, target_password in scenarios:

    stored_hash_argon = a.hash(target_password)
    stored_hash_sha = hashlib.sha256(target_password.encode()).hexdigest()
    runs = 3
    sha_times = []
    argon_times = []
    argon_attempts = 0
    sha_attempts = 0
    found_argon2_password = None
    found_sha256_password = None

    
    for run in range(runs):

        #Argon metod

        found, attempts, elapsed = attack_argon2(stored_hash_argon, passwords)
        argon_attempts += attempts
        argon_times.append(elapsed)
        found_argon2_password = found

        # SHA-256 metod

        found, attempts, elapsed = attack_sha_256(stored_hash_sha, passwords)
        sha_times.append(elapsed)
        sha_attempts += attempts
        found_sha256_password = found

        sha_min = round(min(sha_times) * 1000, 4)
        sha_max = round(max(sha_times) * 1000, 4)
        argon_min = round(min(argon_times) * 1000, 4)
        argon_max = round(max(argon_times) * 1000, 4)
        sha_average = round((sum(sha_times) / len(sha_times)) * 1000, 4)
        argon_average = round((sum(argon_times) / len(argon_times)) * 1000, 4)

    print(f"\n=== Scenario: {scenario_name} ===")
    print('Argon2:')
    print('Average: ', argon_average)
    print('Min: ', argon_min)
    print('Max: ', argon_max)
    print('SHA-256:')
    print('Average: ', sha_average)
    print('Min: ', sha_min)
    print('Max: ', sha_max)
    results_rows.append({
    "Scenario": scenario_name,
    "Algorithm": "Argon2",
    "Dictionary size": len(passwords),
    "Runs": runs,
    "Found": found_argon2_password is not None,
    "Average attempts": round(argon_attempts / runs, 2),
    "Average time (ms)": argon_average,
    "Min time (ms)": argon_min,
    "Max time (ms)": argon_max,
    })
    results_rows.append({
        "Scenario": scenario_name,
        "Algorithm": "SHA-256",
        "Dictionary size": len(passwords),
        "Runs": runs,
        "Found": found_sha256_password is not None,
        "Average attempts": round(sha_attempts / runs, 2),
        "Average time (ms)": sha_average,
        "Min time (ms)": sha_min,
        "Max time (ms)": sha_max,
    })

result_file.parent.mkdir(parents = True, exist_ok = True)

fieldnames = [
    "Scenario", "Algorithm", "Dictionary size", "Runs",
    "Found", "Average attempts", "Average time (ms)",
    "Min time (ms)", "Max time (ms)",
]

with open(result_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results_rows)