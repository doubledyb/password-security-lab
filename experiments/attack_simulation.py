from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from pathlib import Path
import time
import hashlib
import csv


project_root = Path(__file__).parent.parent
result_file = project_root / "results" / "hashing_benchmark.csv"

a = PasswordHasher()

runs = 30
ms = 1000

sha_hash_times = []
argon_hash_times = []
sha_correct_times = []
argon_correct_times = []
sha_wrong_times = []
argon_wrong_times = []

password_true = "MyPassword123"
password_false = "NotMyPassword321"
bytes_wrong_password = password_false.encode()
bytes_password = password_true.encode()
stored_hash_sha = hashlib.sha256(bytes_password).hexdigest()
stored_hash_argon = a.hash(password_true)

for run in range(runs):

    # SHA-256

    start = time.perf_counter() 
    test_hash_sha = hashlib.sha256(bytes_password).hexdigest()
    end = time.perf_counter()

    sha_hash_times.append(end - start)
# --------------------------------------------------
    start = time.perf_counter()
    test2_hash_sha = hashlib.sha256(bytes_password).hexdigest()

    assert test2_hash_sha == stored_hash_sha, 'Warning'

    end = time.perf_counter()

    sha_correct_times.append(end - start)
# --------------------------------------------------
    start = time.perf_counter()

    test3_hash_sha = hashlib.sha256(bytes_wrong_password).hexdigest()

    assert test3_hash_sha != stored_hash_sha, 'Warning'

    end = time.perf_counter()
    sha_wrong_times.append(end - start)

    # Argon2

    start = time.perf_counter() 
    test_hash_argon = a.hash(password_true)
    end = time.perf_counter()

    argon_hash_times.append(end - start)
# --------------------------------------------------
    start = time.perf_counter()

    a.verify(stored_hash_argon, password_true)
    end = time.perf_counter()

    argon_correct_times.append(end - start)
# --------------------------------------------------
    start = time.perf_counter()

    try: 

        a.verify(stored_hash_argon, password_false)

    except VerifyMismatchError:

        end = time.perf_counter()

        argon_wrong_times.append(end - start)

assert len(sha_hash_times) == len(sha_wrong_times) == len(sha_correct_times) == len(argon_wrong_times) == len(argon_correct_times) == len(argon_hash_times) == runs, "Warning"

print("SHA-256 Hashing:")
print("Average time:", round((sum(sha_hash_times) / len(sha_hash_times)) * ms, 4))
print("Minimum time:", round(min(sha_hash_times) * ms, 4))
print("Maximum time:", round(max(sha_hash_times) * ms, 4))

print("SHA-256 Correct Password Verification:")
print("Average time:", round((sum(sha_correct_times) / len(sha_correct_times)) * ms, 4))
print("Minimum time:", round(min(sha_correct_times) * ms, 4))
print("Maximum time:", round(max(sha_correct_times) * ms, 4))

print("SHA-256 Incorrect Password Verification:")
print("Average time:", round((sum(sha_wrong_times) / len(sha_wrong_times)) * ms, 4))
print("Minimum time:", round(min(sha_wrong_times) * ms, 4))
print("Maximum time:", round(max(sha_wrong_times) * ms, 4))


print("Argon2 Hashing:")
print("Average time:", round((sum(argon_hash_times) / len(argon_hash_times)) * ms, 4))
print("Minimum time:", round(min(argon_hash_times) * ms, 4))
print("Maximum time:", round(max(argon_hash_times) * ms, 4))

print("Argon2 Correct Password Verification:")
print("Average time:", round((sum(argon_correct_times) / len(argon_correct_times)) * ms, 4))
print("Minimum time:", round(min(argon_correct_times) * ms, 4))
print("Maximum time:", round(max(argon_correct_times) * ms, 4))

print("Argon2 Incorrect Password Verification:")
print("Average time:", round(sum(argon_wrong_times) / len(argon_wrong_times) * ms, 4))
print("Minimum time:", round(min(argon_wrong_times) * ms, 4))
print("Maximum time:", round(max(argon_wrong_times) * ms, 4))

print("Hash-ratio:", round((sum(argon_hash_times) / len(argon_hash_times)) / (sum(sha_hash_times) / len(sha_hash_times)), 2),  "x")

results = [
    {
        "Algorithm": "SHA-256",
        "Operation": "Hashing",
        "Average time (ms)": round((sum(sha_hash_times) / len(sha_hash_times)) * ms, 4),
        "Minimum time (ms)": round(min(sha_hash_times) * ms, 4),
        "Maximum time (ms)": round(max(sha_hash_times) * ms, 4)
    },
    {
        "Algorithm": "SHA-256",
        "Operation": "Correct verification",
        "Average time (ms)": round((sum(sha_correct_times) / len(sha_correct_times)) * ms, 4),
        "Minimum time (ms)": round(min(sha_correct_times) * ms, 4),
        "Maximum time (ms)": round(max(sha_correct_times) * ms, 4)
    },
    {
        "Algorithm": "SHA-256",
        "Operation": "Incorrect verification",
        "Average time (ms)": round((sum(sha_wrong_times) / len(sha_wrong_times)) * ms, 4),
        "Minimum time (ms)": round(min(sha_wrong_times) * ms, 4),
        "Maximum time (ms)": round(max(sha_wrong_times) * ms, 4)
    },
    {
        "Algorithm": "Argon2",
        "Operation": "Hashing",
        "Average time (ms)": round((sum(argon_hash_times) / len(argon_hash_times)) * ms, 4),
        "Minimum time (ms)": round(min(argon_hash_times) * ms, 4),
        "Maximum time (ms)": round(max(argon_hash_times) * ms, 4)
    },
    {
        "Algorithm": "Argon2",
        "Operation": "Correct verification",
        "Average time (ms)": round((sum(argon_correct_times) / len(argon_correct_times)) * ms, 4),
        "Minimum time (ms)": round(min(argon_correct_times) * ms, 4),
        "Maximum time (ms)": round(max(argon_correct_times) * ms, 4)
    },
    {
        "Algorithm": "Argon2",
        "Operation": "Incorrect verification",
        "Average time (ms)": round((sum(argon_wrong_times) / len(argon_wrong_times)) * ms, 4),
        "Minimum time (ms)": round(min(argon_wrong_times) * ms, 4),
        "Maximum time (ms)": round(max(argon_wrong_times) * ms, 4)
    }
]

with open(result_file, 'w', newline = "") as file:
    writer = csv.DictWriter(file, fieldnames= ["Algorithm", "Operation", "Average time (ms)", "Minimum time (ms)", "Maximum time (ms)"])
    writer.writeheader()
    writer.writerows(results)