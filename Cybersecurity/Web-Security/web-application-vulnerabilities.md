# Day 6 – Web Application Vulnerabilities

## 1. Introduction

A web application vulnerability is a weakness or security flaw in a website or web application that attackers may exploit.

These vulnerabilities can affect user information, databases and application security.

## 2. SQL Injection (SQLi)

SQL Injection is a security vulnerability in which an attacker manipulates database queries through untrusted input.

### Risks
- Unauthorized database access.
- Data theft.
- Modification or deletion of information.

### Prevention
- Use parameterized queries.
- Validate user input.
- Apply proper database permissions.

## 3. Cross-Site Scripting (XSS)

Cross-Site Scripting is a vulnerability in which malicious scripts are injected into web pages and executed in another user's browser.

### Risks
- Session theft.
- Unauthorized actions.
- Manipulation of webpage content.

### Prevention
- Encode output properly.
- Sanitize untrusted input.
- Use Content Security Policy (CSP).

## 4. Cross-Site Request Forgery (CSRF)

CSRF is an attack that tricks an authenticated user into performing an unwanted action on a website.

### Risks
- Unauthorized account changes.
- Unwanted transactions.
- Changes to user settings.

### Prevention
- Use CSRF tokens.
- Verify request origin.
- Use appropriate cookie settings such as SameSite.

## 5. Broken Access Control

Broken Access Control occurs when an application does not properly enforce restrictions on what authenticated users are allowed to access.

### Risks
- Unauthorized access to private information.
- Modification of other users' data.
- Access to restricted functions.

### Prevention
- Apply role-based access control.
- Verify permissions on the server.
- Follow the principle of least privilege.

## 6. Importance of Web Application Security

- Protects sensitive user information.
- Prevents unauthorized access.
- Maintains user privacy.
- Protects databases and systems.
- Builds trust in web applications.

## Conclusion

Web application security is essential for protecting websites and their users. Developers should identify vulnerabilities, follow secure coding practices and regularly test applications to maintain security.
