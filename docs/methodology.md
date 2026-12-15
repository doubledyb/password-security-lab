# Methodology

## 1. Environment & Software Stack
All experiments were executed locally under identical hardware and software conditions to ensure reproducibility and fair relative comparison:
- **Hardware:** Apple MacBook Air (Apple M4)
- **Python Version:** Python 3.9.6
- **Cryptography Library:** `argon2-cffi==25.1.0` (`PasswordHasher` defaults: `time_cost=3`, `memory_cost=65536` KiB / 64 MiB, `parallelism=4`)
- **Standard Library & Visualization:** `hashlib`, `itertools.product`, `time.perf_counter()`, `csv`, `matplotlib`, `numpy`

Timing measurements used `time.perf_counter()` to capture high-resolution wall-clock duration.

## 2. Experimental Design

### Experiment 1: Single Hashing & Verification Benchmark (`experiments/attack_simulation.py`)
- Compares raw `SHA-256` against `Argon2` across three operations: hash creation, correct password verification, and incorrect password verification.
- Each operation is repeated **30 times**; average, minimum, and maximum durations (in milliseconds) are exported to `results/hashing_benchmark.csv`.

### Experiment 2: Offline Dictionary Attack Simulation (`experiments/dictionary_attack.py`)
- Simulates an offline dictionary attack against a local test wordlist (`data/passwords.txt`) under three target-position scenarios:
  1. `Beginning` (first entry in the dictionary)
  2. `End` (last entry in the dictionary)
  3. `Not Found` (a password absent from the dictionary)
- Records attempts and execution time across repeated runs and exports aggregated statistics to `results/dictionary_attack.csv`.

### Experiment 3: Argon2 Parameter Sensitivity (`experiments/argon2_benchmark.py`)
- Applies a controlled variable approach (varying one parameter at a time while holding the other two at baseline `time_cost=3`, `memory_cost=65536` KiB, `parallelism=4`) across **10 runs** per configuration:
  - `time_cost`: `[1, 2, 3, 4, 5, 6]`
  - `memory_cost`: `[8192, 16384, 32768, 65536, 131072, 262144]` KiB (8–256 MiB)
  - `parallelism`: `[1, 2, 4, 8]` threads
- Exports results to `results/argon2_benchmark.csv`.

### Experiment 4: Brute-Force Space & Scaling Model (`experiments/brute_force_attack.py`)
- Real exhaustive brute-force of realistic 8–12 character Argon2 passwords can take centuries or millions of years locally and is infeasible to run directly.
- Therefore, this experiment combines **bounded real measurement** with **analytical scaling**:
  1. Measures actual single-process cracking speed (`guesses/sec`) on small bounded spaces (`digits` length 2 for Argon2; `lowercase` length 4 for SHA-256).
  2. Extrapolates worst-case and average-case cracking times across password lengths `[2, 4, 6, 8, 10, 12]` and four character sets (`digits`, `lowercase`, `lowercase+digits`, `full_printable`) using `search_space = charset_size ** length` and `time = search_space / measured_speed`.
- Exports both `measured` and `estimated` rows to `results/brute_force_attack.csv`.

## 3. Data & Ethical Boundaries
All tests were performed strictly offline against locally generated test hashes and a small synthetic dictionary (`data/passwords.txt`). No real user credentials or external services were targeted.

## 4. Limitations
1. **Single-threaded Python baseline:** Measurements reflect single-process CPU execution in Python, representing a lower bound on attacker speed. Real-world adversaries use GPUs or ASICs, which accelerate unsalted/salted SHA-256 by orders of magnitude while being constrained by Argon2's memory-hard design.
2. **Dictionary scale:** `data/passwords.txt` is a compact test list meant to isolate position effects (`Beginning`, `End`, `Not Found`); real breach dictionaries (e.g., `rockyou.txt`) contain millions of entries.
3. **Unsalted SHA-256 baseline:** SHA-256 was tested without per-password salt to illustrate raw fast-hash behavior; adding a salt prevents rainbow tables and hash reuse detection, but does not meaningfully slow down offline brute-force against a single hash.