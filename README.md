# Student Portal – Token-Based Authentication System

## 1. About the Project

This project was developed as part of understanding **Token-Based Authentication**, a topic from Cryptography and Network Security Course.

The objective is to understand how authentication tokens are generated, validated, and used to provide secure access to protected resources in a web application.

The project demonstrates a simple Student Portal where students log in using their credentials and access their academic results using an authentication token.

## 2. Project Overview

Traditional authentication requires users to provide their username and password during login. In token-based authentication, the server verifies the credentials once and generates a unique token.

The client uses this token for subsequent requests instead of repeatedly sending the password.

Our application demonstrates:

- Student login using username and password.
- Generation of unique authentication tokens.
- Access to protected student results using a valid token.
- Rejection of missing and invalid tokens.
- Token expiration after a specified time.
- Logout functionality and token revocation.

## 3. Tech Stack

| Technology              | Purpose                              |
| Python                  | Backend programming                  |
| Flask                   | Web framework and API development    |
| HTML                    | Login page and dashboard structure   |
| CSS                     | Frontend styling                     |
| JavaScript              | API communication and token handling |
| Postman                 | API testing                          |
| Python `secrets` module | Secure random token generation       |

## 4. Project Structure

token/
│
├── app.py
├── test_app.py
├── requirements.txt
├── .gitignore
├── README.md
├── POSTMAN_TESTING.md
│
└── templates/
    └── index.html

- `app.py` – Contains the Flask server, authentication logic and API endpoints.
- `templates/index.html` – Contains the student login page and dashboard.
- `venv/` – Python virtual environment containing project dependencies.

## 5. Installations Required

Make sure the following are installed:

1. Python 3
2. Visual Studio Code
3. Postman (for API testing)

### Install Flask

Open the project folder in VS Code and execute the following commands in the terminal.

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment (Windows):

```bash
venv\Scripts\activate
```

Install Flask:

```bash
pip install flask
```

The `secrets` and `datetime` modules are part of Python's standard library and do not require separate installation.

## 6. How to Run the Project

**Step 1:** Open the project folder in VS Code.

**Step 2:** Activate the virtual environment.

```bash
venv\Scripts\activate
```

**Step 3:** Start the Flask application.

```bash
python app.py
```

**Step 4:** Open a web browser and visit:

```text
http://127.0.0.1:5000
```

**Step 5:** Enter the demo login credentials:

| Field    | Value      |
| Username | student123 |
| Password | 12345      |

**Step 6:** Click Login to access the Student Dashboard.

## 7. Working of the Project

The application follows these steps:

### 1. User Login
The student enters their username and password through the login page.

### 2. Credential Verification
The Flask server checks whether the entered credentials are valid.

### 3. Token Generation
After successful authentication, the server generates a unique random token using Python's `secrets` module.

### 4. Token Storage
The generated token is associated with the student's username and an expiry time. The token is stored on the server, while the client stores it in browser session storage.

### 5. Accessing Protected Resources
When the student requests their results, the browser sends the token in the HTTP Authorization header:

```text
Authorization: Bearer <access_token>
```

### 6. Token Validation
The server checks whether:
- The token is present.
- The token exists in the server's token store.
- The token has not expired.

If all checks pass, access is granted and student results are returned.

### 7. Token Expiration
Each token has a validity period of **5 minutes**. Once the expiry time is reached, the server rejects the token and requires the student to log in again.

### 8. Logout
When the student clicks Logout, the server deletes the token from its token store. The revoked token can no longer be used to access protected resources.

## 8. API Endpoints

| Endpoint           | Method | Description                                     |
| `/`                | GET    | Displays the student login page                 |
| `/login`           | POST   | Verifies credentials and generates a token      |
| `/student/results` | GET    | Provides student results after token validation |
| `/logout`          | POST   | Revokes the current authentication token        |

## 9. Testing Scenarios

The following scenarios can be tested using Postman or the web application.

| Test Case                            | Expected Result  |
| Login with valid credentials         | Login successful |
| Login with invalid credentials       | 401 Unauthorized |
| Access results with a valid token    | 200 OK           |
| Access results without a token       | 401 Unauthorized |
| Access results with an invalid token | 401 Unauthorized |
| Access results with an expired token | 401 Unauthorized |
| Access results after logout          | 401 Unauthorized |

## 10. Key Concepts Demonstrated

- Authentication and authorization
- Token generation
- Bearer token mechanism
- Protected API endpoints
- Token validation
- Token expiration
- Token revocation
- HTTP status codes (200 OK and 401 Unauthorized)

## 11. Limitations

This project is a basic educational implementation intended to demonstrate token-based authentication.

- User credentials are hardcoded for demonstration.
- Tokens are stored in server-side in-memory storage.
- Tokens are stored in browser session storage.
- Restarting the Flask server clears all active tokens.
- HTTPS and production-level password security are not configured.

These features would need to be improved for a real-world application.

## 12. Conclusion

This project demonstrates how token-based authentication works in a web application. It shows how a server generates a token after successful login and uses that token to control access to protected resources.

Through this implementation, the concepts of token generation, validation, expiration and revocation are demonstrated practically, helping to understand the role of token-based authentication in securing web applications.