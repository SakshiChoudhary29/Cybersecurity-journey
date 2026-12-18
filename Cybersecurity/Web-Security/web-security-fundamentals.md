
# Day 5 - Web Security Fundamentals

## 1. What is Web Security?
Web security is the practice of protecting websites,
web applications, servers and user information
from cyber threats and unauthorized access.

## 2. HTTP
HTTP stands for Hypertext Transfer Protocol.

It is used for communication between web browsers
and web servers.

## 3. HTTPS
HTTPS stands for Hypertext Transfer Protocol Secure.

It uses TLS encryption to protect communication
between browsers and servers.

### Difference Between HTTP and HTTPS

| HTTP | HTTPS |
|---|---|
| Not encrypted by default | Uses TLS encryption |
| Less secure | More secure |
| Uses http:// | Uses https:// |
| No TLS certificate required | Uses TLS certificate |

## 4. Cookies
Cookies are small pieces of data stored by a browser.

Uses:
- Remembering login sessions.
- Storing user preferences.
- Maintaining shopping cart information.

## 5. Sessions
A session maintains information about a user's
activity across multiple requests.

Example:
1. User logs into a website.
2. Server creates a session.
3. Browser receives a session identifier.
4. Server recognizes the user through the session.

## 6. Cookies vs Sessions

| Cookies | Sessions |
|---|---|
| Usually stored in browser | Usually stored on server |
| Can store preferences | Maintains user activity |
| Can persist longer | Often expires after inactivity |

## 7. Browser-Server Communication

1. User enters a website address.
2. Browser uses DNS to locate the server.
3. Browser sends an HTTP/HTTPS request.
4. Server processes the request.
5. Server may communicate with a database.
6. Server sends a response.
7. Browser displays the webpage.

## 8. Common Web Security Attacks

### SQL Injection
An attack that manipulates database queries
through malicious input.

Prevention:
- Parameterized queries.
- Input validation.
- Least-privilege access.

### Cross-Site Scripting (XSS)
An attack where malicious scripts are injected
into webpages and executed in users' browsers.

Prevention:
- Output encoding.
- Input validation.
- Content Security Policy.

### Cross-Site Request Forgery (CSRF)
An attack that tricks an authenticated browser
into making an unwanted request.

Prevention:
- CSRF tokens.
- SameSite cookies.
- Request verification.

### Session Hijacking
An attacker misuses a valid session identifier
to impersonate a user.

Prevention:
- HTTPS.
- Secure cookies.
- Session expiration.
- Session ID regeneration.

## 9. Important Security Terms

- TLS: Secures network communication.
- DNS: Converts domain names into IP addresses.
- Firewall: Filters network traffic.
- Encryption: Protects readable information.
- Authentication: Verifies identity.
- Authorization: Controls permissions.

## 10. Conclusion
Web security protects websites, applications and
users from cyber threats. Understanding HTTP,
HTTPS, cookies, sessions and common attacks
is essential for learning cybersecurity.
