# Cryptography Fundamentals

## 1. What is Cryptography?

Cryptography is the technique of protecting information by converting readable data into an unreadable format to prevent unauthorized access.

It helps maintain data confidentiality, integrity, and authenticity.

## 2. Plaintext and Ciphertext

**Plaintext:** The original readable message before encryption.

Example:
```text
HELLO
```

**Ciphertext:** The unreadable or encrypted message produced after encryption.

Example:
```text
KHOOR
```

## 3. Encryption and Decryption

**Encryption:** The process of converting plaintext into ciphertext using an algorithm and a key.

**Decryption:** The process of converting ciphertext back into plaintext using the appropriate key.

## 4. Symmetric Encryption

Symmetric encryption uses the same secret key for both encryption and decryption.

Features:
- Uses one shared secret key.
- Fast and efficient.
- The key must be kept secret.
- Suitable for encrypting large amounts of data.

Example: AES (Advanced Encryption Standard).

## 5. Asymmetric Encryption

Asymmetric encryption uses two mathematically related keys:

- Public Key: Can be shared with others.
- Private Key: Must be kept secret.

One key is used to encrypt or verify information, while the other performs the corresponding decryption or signing operation, depending on the cryptographic scheme.

Example: RSA.

## 6. Hashing

Hashing converts input data into a fixed-length value called a hash or message digest.

Features:
- One-way process in normal cryptographic use.
- Same input produces the same hash.
- Small input changes produce a different hash.
- Used for integrity verification and password storage.

Examples:
- SHA-256
- SHA-512
- SHA-3

Note: MD5 and SHA-1 are considered insecure for collision-resistant security applications.

## 7. Digital Signatures

A digital signature is a cryptographic technique used to verify the authenticity and integrity of digital information.

It helps:
- Verify the sender's identity.
- Detect modifications.
- Provide evidence of message origin.

## 8. Public Key and Private Key

**Public Key:**
- Shared openly.
- Used for encryption or signature verification in suitable schemes.

**Private Key:**
- Kept confidential.
- Used for decryption or creating digital signatures in suitable schemes.

## 9. Caesar Cipher

Caesar Cipher is a simple substitution encryption technique in which each letter is shifted by a fixed number of positions in the alphabet.

Example:

Plaintext: HELLO

Shift: 3

Ciphertext: KHOOR

It is not secure for real-world communication.

## 10. AES (Advanced Encryption Standard)

AES is a symmetric encryption algorithm used to protect digital information.

Features:
- Uses the same secret key for encryption and decryption.
- Supports 128-bit, 192-bit, and 256-bit keys.
- Widely used in modern security systems.

## 11. RSA (Rivest-Shamir-Adleman)

RSA is an asymmetric cryptographic algorithm that uses a public key and a private key.

It is used for applications such as encryption and digital signatures.

## 12. Difference Between Symmetric and Asymmetric Encryption

| Symmetric | Asymmetric |
|---|---|
| Uses one shared secret key | Uses a public-private key pair |
| Generally faster | Generally slower |
| Key sharing must be protected | Public key can be shared |
| Example: AES | Example: RSA |

## 13. Applications of Cryptography

1. Secure online banking.
2. HTTPS communication.
3. Digital signatures.
4. Password protection.
5. Secure messaging.
6. Data protection.
7. Secure file transfer.

## 14. Practical Learning

- Implement a Caesar Cipher using Python.
- Generate a SHA-256 hash using Python.
- Understand AES and RSA.
- Explore how HTTPS protects communication.

## Conclusion

Cryptography is an essential part of cybersecurity. It protects sensitive information through encryption, hashing, and digital signatures. It helps secure communication, verify data integrity, and prevent unauthorized access.
