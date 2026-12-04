from argon2 import PasswordHasher
import time
import csv
from pathlib import Path

project_root = Path(__file__).parent.parent
passwords_file = project_root / "data" / "passwords.txt"
result_file = project_root / "results" / "argon2_benchmark.csv"

def benchmark_config(varied_param, time_cost, memory_cost, parallelism, password, runs) -> dict:

    times = []

    ph = PasswordHasher(time_cost=time_cost, memory_cost=memory_cost, parallelism=parallelism)

    for a in range(runs):

        start = time.perf_counter()

        hashed_password = ph.hash(password)

        end = time.perf_counter()

        times.append(end - start)

    return {
        "Varied Parameter": varied_param,
        "Time Cost": time_cost,
        "Memory Cost kib": memory_cost,
        "Memory Cost Mb": round(memory_cost / 1024, 2),
        "Parallelism": parallelism,
        "Runs": runs,
        "Average time (ms)": round((sum(times) / len(times)) * 1000, 4),
        "Min time (ms)": round(min(times) * 1000, 4),
        "Max time (ms)": round(max(times) * 1000, 4)
    }


base_time = 3
base_memory = 65536
base_parallelism = 4
runs = 10
test_password = "MyPassword:)"

result_rows = []

for tc in [1, 2, 3, 4, 5, 6]: result_rows.append(benchmark_config("time_cost", tc, base_memory, base_parallelism, test_password, runs)) 
for mc in [8192, 16384, 32768, 65536, 131072, 262144]: result_rows.append(benchmark_config("memory_cost", base_time, mc, base_parallelism, test_password, runs))
for p in [1, 2, 4, 8]: result_rows.append(benchmark_config("parallelism", base_time, base_memory, p, test_password, runs))

for i in result_rows:
    print(i)

result_file.parent.mkdir(parents = True, exist_ok = True)
fieldnames = list(result_rows[0].keys())

with open(result_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(result_rows)