# Password Security Lab

In this project, I investigate password storage security and the principles of password hashing. I compare two hashing algorithms: SHA-256 and Argon2.

The project explores password hashing and simulates an offline dictionary attack to evaluate password resistance against guessing attempts.

The main objective is to understand how the computational cost of a hashing algorithm affects the security of password storage against offline attacks.

## Research Questions

1 How does the computational cost of Argon2 affect the time required to perform an offline dictionary attack compared to SHA-256?

2 How do SHA-256 and Argon2 compare in terms of password verification time and computational resource requirements?

3 Why is Argon2 more suitable for secure password storage than SHA-256?

### Hypothesis 1

Argon2 will significantly increase the time to perform an offline dictionary attack compared to SHA-256 because each password verification requires more computational resources and memory.

### Hypothesis 2

Argon2 will require more time and computational resources for password verification than SHA-256 because its configurable parameters allow the algorithm to impose higher computational and memory costs.

### Hypothesis 3

Argon2 is more suitable for secure password storage than SHA-256 because its higher computational and memory costs make offline password guessing significantly more difficult for attackers.

## Theoretical Background

### Password Hashing

Password hashing is a security mechanism used to protect stored passwords. Instead of storing passwords in plaintext, systems store their hashes. This helps prevent attackers from directly reading users' passwords if a database is compromised.

During authentication, the system verifies the password entered by the user against the stored hash. It uses the hashing algorithm and the parameters stored with the hash to check whether the entered password is correct.

### SHA-256

SHA-256 is a cryptographic hash function that produces a fixed-length 256-bit hash. It is deterministic, meaning that the same input always produces the same hash.

Although SHA-256 is widely used in cryptography, it is not suitable for secure password storage. Its high computational speed allows attackers to test a large number of password guesses in a short period of time. Additionally, identical passwords produce identical hashes when no salt is used, which can reveal password reuse across user accounts.

### Argon2

Argon2 is a password-hashing function specifically designed for secure password storage. Unlike SHA-256, it is intentionally computationally expensive and memory-hard, making password guessing more difficult for attackers.

Argon2 uses configurable parameters, including time cost, memory cost, and parallelism. These parameters determine the computational resources required to generate and verify a password hash.

Argon2 also uses a random salt, which means that hashing the same password multiple times usually produces different hashes.

### Salt

A salt is a randomly generated value added to a password during the hashing process. It ensures that identical passwords produce different hashes when different salts are used.

Salt makes precomputed hash tables, such as rainbow tables, ineffective and prevents attackers from efficiently identifying users with identical passwords by comparing their hashes.

A salt is not secret and is stored together with the password hash.

### Offline Dictionary Attack

An offline dictionary attack is a method of password guessing performed without interacting with the target server.

After obtaining a database containing stored password hashes, an attacker uses a dictionary of common and potential passwords to guess the original passwords.

The attacker hashes each password candidate using the appropriate algorithm, salt, and parameters, then compares the result with the stolen hash.

If a match is found, the attacker has successfully identified the original password. Unlike online attacks, offline dictionary attacks are not directly limited by the target website's login attempt restrictions.# password-security-lab
