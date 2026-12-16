# Cybersecurity – Day 03
## Topic: Authentication and Authorization

### 1. Introduction
Authentication and authorization are two important concepts in cybersecurity. They help protect systems, applications and sensitive information from unauthorized access.

### 2. What is Authentication?
Authentication is the process of verifying the identity of a user before allowing access to a system.

Examples:
- Username and password
- Fingerprint recognition
- Face recognition
- OTP verification

### 3. What is Authorization?
Authorization is the process of deciding what resources or actions an authenticated user is allowed to access.

Examples:
- An admin can delete user accounts.
- A student can view their own marks.
- An employee can access assigned company files.

### 4. Authentication vs Authorization

| Authentication | Authorization |
|---|---|
| Verifies user identity. | Determines user permissions. |
| Happens first. | Generally happens after authentication. |
| Answers: Who are you? | Answers: What can you access? |
| Uses passwords, OTPs, biometrics. | Uses roles and access permissions. |

### 5. Types of Authentication

**A. Password-Based Authentication**
Users enter a username and password to prove their identity.

**B. Biometric Authentication**
Uses unique physical characteristics such as fingerprints or facial recognition.

**C. OTP Authentication**
A One-Time Password is a temporary code used to verify a user's identity.

**D. Multi-Factor Authentication (MFA)**
MFA uses two or more different authentication factors to improve account security.

### 6. What is MFA?
Multi-Factor Authentication adds an extra layer of security by requiring multiple forms of verification.

Example:
1. Enter your password.
2. Enter the OTP sent to your registered device.

Even if someone knows the password, the additional factor can help prevent unauthorized access.

### 7. What is Access Control?
Access control is a security mechanism that determines who can access specific resources and what actions they can perform.

Common types:
- Role-Based Access Control (RBAC)
- Attribute-Based Access Control (ABAC)
- Discretionary Access Control (DAC)
- Mandatory Access Control (MAC)

### 8. Real-Life Example
Consider a college management system:

- A student logs in using a username and password. This is authentication.
- The system allows the student to view their marks but not modify them. This is authorization.
- An administrator may have permission to update student records.

### 9. Best Security Practices
- Use strong and unique passwords.
- Enable Multi-Factor Authentication.
- Never share OTPs or passwords.
- Give users only the permissions they need.
- Review access permissions regularly.
- Log out from shared devices.

### 10. Conclusion
Authentication verifies the identity of users, whereas authorization controls their access to resources. Both are essential for maintaining confidentiality, integrity and security in computer systems.
