# Day 08 – Authentication and Authorization

## 1. Introduction

Authentication and Authorization are two important concepts in cybersecurity. They help protect computer systems, applications, networks, and sensitive information from unauthorized access.

## 2. What is Authentication?

Authentication is the process of verifying the identity of a user or system.

It checks whether a person is actually who they claim to be.

### Examples:
- Entering a username and password.
- Using a fingerprint to unlock a phone.
- Face recognition.
- Entering an OTP received on a registered device.

### Common Authentication Factors

1. **Something You Know:** Password, PIN or security question.
2. **Something You Have:** Mobile phone, security token or smart card.
3. **Something You Are:** Fingerprint, face or iris recognition.

## 3. What is Authorization?

Authorization is the process of determining what an authenticated user is allowed to access or do.

It defines the permissions and privileges given to a user.

### Examples:
- A student can view marks but cannot change them.
- A teacher can upload and update student marks.
- An administrator can manage the complete system.
- An employee can access only the files permitted by their role.

## 4. Difference Between Authentication and Authorization

| Authentication | Authorization |
|---|---|
| Verifies user identity. | Determines user permissions. |
| Checks who you are. | Checks what you can do. |
| Happens before authorization. | Usually happens after authentication. |
| Uses passwords, OTPs and biometrics. | Uses roles, permissions and access policies. |
| Example: Logging into an account. | Example: Accessing an admin dashboard. |

## 5. What is Multi-Factor Authentication (MFA)?

Multi-Factor Authentication (MFA) is a security method that requires users to provide two or more different authentication factors to verify their identity.

It adds an extra layer of security to accounts.

### Example:

When logging into an account:
1. Enter your password.
2. Enter an OTP from an authenticator app.

Even if someone knows your password, they may not be able to access your account without the additional factor.

### Benefits of MFA

- Improves account security.
- Reduces the risk of unauthorized access.
- Protects sensitive information.
- Makes stolen passwords less useful to attackers.

## 6. What is Role-Based Access Control (RBAC)?

Role-Based Access Control (RBAC) is an access control method in which permissions are assigned according to the roles of users.

Users receive permissions based on their responsibilities.

### Example:

In a college management system:

| Role | Permissions |
|---|---|
| Student | View marks and attendance. |
| Teacher | Upload marks and attendance. |
| Administrator | Manage users and system settings. |

### Benefits of RBAC

- Controls access to sensitive information.
- Makes permission management easier.
- Reduces unauthorized access.
- Helps organizations manage user responsibilities.

## 7. Real-Life Examples

### Example 1: ATM

- Authentication: Entering an ATM PIN.
- Authorization: Accessing permitted banking services.

### Example 2: College Portal

- Authentication: Logging in with student credentials.
- Authorization: Viewing personal attendance and marks.

### Example 3: Online Shopping

- Authentication: Logging into an online shopping account.
- Authorization: Accessing permitted account information and performing allowed actions.

## 8. Importance in Cybersecurity

Authentication and authorization are important because:

1. They protect user accounts.
2. They prevent unauthorized access.
3. They protect confidential information.
4. They help maintain data privacy.
5. They support secure access management.
6. They reduce security risks.

## 9. Conclusion

Authentication verifies the identity of a user, whereas authorization determines the resources and actions that the user is permitted to access. Both are essential for maintaining the security of applications, networks and computer systems.

---

**Day 08 Completed – Authentication and Authorization** 🔐
