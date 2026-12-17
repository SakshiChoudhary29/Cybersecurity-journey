# Day 04 – Password Security and Hashing

## 1. What is Password Security?
Password security refers to the methods used to protect passwords from unauthorized access, theft and misuse.

It helps protect personal information, accounts and computer systems.

## 2. Strong vs Weak Passwords

### Strong Password
A strong password:
- Contains uppercase and lowercase letters.
- Includes numbers and special characters.
- Is sufficiently long (preferably 14 or more characters).
- Is unique for every account.
- Is difficult to guess.

Example (illustrative): `T9#mQ2!vLp7@xR4`

### Weak Password
A weak password:
- Uses simple words or common patterns.
- Contains personal information.
- Uses predictable combinations.
- Is reused across multiple accounts.

Examples: `123456`, `password123`

## 3. What is Hashing?
Hashing is a process of converting input data into a fixed-length output called a hash value or digest.

It is commonly used to verify data integrity and protect stored passwords.

Important properties:
- One-way process in normal cryptographic use.
- Same input produces the same hash with the same algorithm.
- A small input change produces a significantly different hash.
- Different inputs can theoretically produce the same hash (collision).

## 4. What is SHA-256?
SHA-256 stands for Secure Hash Algorithm 256-bit.

It belongs to the SHA-2 family and generates a 256-bit hash value (64 hexadecimal characters).

It is used for:
- Data integrity verification.
- Digital signatures.
- Security applications.
- File verification.

Note: SHA-256 alone is not recommended for storing passwords because it is very fast to calculate.

## 5. What is Salting?
A salt is a unique random value added to a password before hashing.

Purpose:
- Makes identical passwords produce different stored hashes.
- Helps defend against precomputed hash attacks.
- Makes large-scale password cracking more difficult.

A unique salt should be generated for every password.

## 6. Hashing vs Encryption

|               Hashing             |        Encryption                    |
|-----------------------------------|--------------------------------------|
| One-way process.                  | Reversible with the correct key. |
| No decryption process.            | Can be decrypted. |
| Used for integrity verification.  | Used for data confidentiality. |
| Example: SHA-256.                 | Example: AES. |

## 7. What is Plaintext Password Storage?
Plaintext password storage means saving passwords in their original readable form.

It is dangerous because anyone who gains access to the database may read the passwords directly.

Passwords should never be stored in plaintext.

## 8. Secure Password Storage
Modern applications should use dedicated password-hashing algorithms such as:
- Argon2id.
- bcrypt.
- scrypt.
- PBKDF2.

These algorithms are designed to make password guessing more expensive.

They use salts and configurable computational costs.

## 9. What is a Brute Force Attack?
A brute force attack is an attempt to guess a password by trying many possible combinations.

Prevention methods:
- Use strong and unique passwords.
- Enable multi-factor authentication (MFA).
- Implement login attempt limits.
- Use secure password hashing.
- Monitor suspicious login activity.

## 10. Important Security Practices
1. Never share passwords.
2. Use a password manager.
3. Enable MFA.
4. Avoid using the same password on different websites.
5. Never store passwords in plaintext.
6. Use secure password hashing algorithms.

## 11. Conclusion
Password security is an essential part of cybersecurity. Hashing, salting, strong passwords and multi-factor authentication help protect user accounts against unauthorized access.

---
**Learning Track:** Cybersecurity  
**Day:** 04  
**Topic:** Password Security and Hashing
