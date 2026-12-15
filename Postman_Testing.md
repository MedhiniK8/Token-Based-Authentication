# Postman API Testing

## Overview

The backend APIs of the Student Portal were manually tested using Postman to verify the working of token-based authentication.

## API Testing

| Test Case                 | Method | Endpoint             | Expected Result   |
| Student Login             | POST   | `/login`             | 200 OK            |
| Invalid Credentials       | POST   | `/login`             | 401 Unauthorized  |
| Access Without Token      | GET    | `/student/results`   | 401 Unauthorized  |
| Access With Valid Token   | GET    | `/student/results`   | 200 OK            |
| Access With Invalid Token | GET    | `/student/results`   | 401 Unauthorized  |
| Logout                    | POST   | `/logout`            | 200 OK            |
| Reuse Revoked Token       | GET    | `/student/results`   | 401 Unauthorized  |

## Token Expiration Testing

Token expiration was tested by temporarily reducing the token validity period and attempting to access protected resources after expiry.

The server correctly rejected the expired token with a `401 Unauthorized` response.

## Conclusion

Postman was used to manually verify successful authentication, protected resource access, invalid token rejection, token expiration and logout functionality.