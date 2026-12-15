# Conclusions & Hypothesis Evaluation

## 1. Summary of Findings (from `results/*.csv`)
- **Hashing & Verification (`hashing_benchmark.csv`):** Argon2 averages **61.57 ms** to hash and **57.69–58.01 ms** to verify, whereas SHA-256 averages **0.0127 ms** to hash and **0.0013–0.0027 ms** to verify — making Argon2 roughly **4,848×** slower for hashing and **21,000×–44,600×** slower for verification. Argon2 verification times for correct (**57.69 ms**) and incorrect (**58.01 ms**) passwords show negligible difference, avoiding meaningful timing leaks.
- **Offline Dictionary Attack (`dictionary_attack.csv`):** Across a 7-word test dictionary (`3 runs`), Argon2 slowed down every scenario by thousands of times compared to SHA-256:
  - `Beginning` (1 attempt): **44.28 ms** (Argon2) vs **0.0110 ms** (SHA-256) — **~4,025×** slower
  - `End` (7 attempts): **193.86 ms** (Argon2) vs **0.0128 ms** (SHA-256) — **~15,145×** slower
  - `Not Found` (7 attempts): **197.07 ms** (Argon2) vs **0.0114 ms** (SHA-256) — **~17,287×** slower
- **Argon2 Parameter Tuning (`argon2_benchmark.csv`):**
  - Increasing `time_cost` (`1 → 6`) scaled average hashing time linearly from **14.28 ms** to **51.68 ms** (~3.6×).
  - Increasing `memory_cost` (`8 MB → 256 MB`) scaled average hashing time nearly linearly from **3.10 ms** to **114.02 ms** (~36.8×).
  - Increasing `parallelism` (`1 → 8` threads) **reduced** wall-clock hashing time on the multi-core Apple M4 CPU from **96.17 ms** (1 thread) down to **20.30 ms** (8 threads, ~4.7× speedup), because multiple cores process the fixed 64 MiB memory lanes concurrently.
- **Brute-Force Scaling (`brute_force_attack.csv`):** Measured local single-process cracking speed was **31.31 guesses/sec** for Argon2 versus **1,766,358.76 guesses/sec** for SHA-256 (~**56,415×** faster for SHA-256). Under these measured speeds:
  - A 6-character `lowercase` password takes **174.89 sec (~2.9 min)** under SHA-256 versus **~114 days (0.31 years)** under Argon2.
  - A 6-character `lowercase+digits` password takes **1,232.36 sec (~20.5 min)** under SHA-256 versus **2.20 years** under Argon2.
  - An 8-character `full_printable` password takes **109.36 years** under SHA-256 versus **~6.17 million years** under Argon2 at single-machine speeds.

## 2. Answering the Research Questions
1. **How does Argon2's computational cost affect offline dictionary attacks compared to SHA-256?**
   It multiplies the cost of every single password guess by roughly 4,000×–17,000× in our dictionary tests, turning sub-millisecond wordlist scans into multi-hundred-millisecond (or multi-year at real dictionary scale) operations.
2. **How do SHA-256 and Argon2 compare in verification time and resource usage?**
   SHA-256 finishes in microseconds with negligible memory, while Argon2 deliberately consumes tens of milliseconds of CPU time (~58–62 ms) and 64 MiB of RAM by default. For a legitimate user logging in once, ~60 ms is barely noticeable; for an attacker testing millions of candidates, it becomes a severe computational bottleneck.
3. **Why is Argon2 more suitable for secure password storage than SHA-256?**
   Because Argon2 combines **automatic per-password random salting** (preventing rainbow tables and duplicate-hash detection) with **tunable CPU and memory-hard costs** (slowing down both single-CPU and parallel GPU/ASIC offline cracking).

## 3. Hypothesis Verification
- **Hypothesis 1 (Confirmed):** Argon2 drastically increased offline dictionary attack duration across all tested positions (`Beginning`, `End`, `Not Found`).
- **Hypothesis 2 (Confirmed):** Argon2 required substantially more time and memory per verification (~4,848×–44,600× slower than SHA-256), and parameter sweeps directly demonstrated how `time_cost`, `memory_cost`, and `parallelism` control this cost.
- **Hypothesis 3 (Confirmed):** The combined benchmark, dictionary, and brute-force scaling data show that Argon2 makes offline password guessing dramatically harder while keeping legitimate login latency acceptable.

## 4. Practical Recommendations
1. Never store passwords with general-purpose fast hashes (MD5, SHA-1, SHA-256), even with salt.
2. Use a memory-hard KDF such as **Argon2id** (`argon2-cffi` defaults or tuned `memory_cost >= 64 MiB`, `time_cost >= 3`, matched to server CPU cores).
3. Enforce strong password policies (minimum length `>= 8–12` characters, broad character set, and blocking known leaked/weak passwords) alongside proper hashing, since slow hashing cannot protect a trivial dictionary password like `123456`.