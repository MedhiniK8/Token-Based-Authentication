
from flask import Flask, request, jsonify, render_template
import secrets
from datetime import datetime, timedelta, timezone

app = Flask(__name__)

# Demo student credentials
users = {
    "student123": "12345"
}

# Store generated tokens
tokens = {}

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    # Verify login credentials
    if username not in users or users[username] != password:
        return jsonify({"message": "Invalid username or password"}), 401

    # Generate a secure random token
    token = secrets.token_urlsafe(32)

    # Set token expiry time (5 minutes)
    expiry = datetime.now(timezone.utc) + timedelta(minutes=5)

    # Store token and associated user
    tokens[token] = {
        "username": username,
        "expiry": expiry
    }

    return jsonify({
        "message": "Login successful",
        "access_token": token,
        "token_type": "Bearer",
        "expires_in": 300
    }), 200


@app.route("/student/results", methods=["GET"])
def get_results():

    # Read the Authorization header
    auth_header = request.headers.get("Authorization")

    # Check whether token is provided
    if not auth_header or not auth_header.startswith("Bearer "):
        return jsonify({"message": "Token missing"}), 401

    # Extract the token
    token = auth_header.split(" ")[1]

    # Check whether token exists
    if token not in tokens:
        return jsonify({"message": "Invalid token"}), 401

    # Check token expiry
    token_data = tokens[token]

    if datetime.now(timezone.utc) >= token_data["expiry"]:
        del tokens[token]
        return jsonify({"message": "Token expired"}), 401

    # Return student results
    return jsonify({
        "message": "Access granted",
        "student": token_data["username"],
        "results": {
            "Deep Learning": "85",
            "Computer Networks": "90",
            "Cryptography": "88"
        }
    }), 200


@app.route("/logout", methods=["POST"])
def logout():

    # Read the Authorization header
    auth_header = request.headers.get("Authorization")

    if not auth_header or not auth_header.startswith("Bearer "):
        return jsonify({"message": "Token missing"}), 401

    # Extract token
    token = auth_header.split(" ")[1]

    # Check token validity
    if token not in tokens:
        return jsonify({"message": "Invalid token"}), 401

    # Revoke the token
    del tokens[token]

    return jsonify({
        "message": "Logout successful. Token revoked."
    }), 200

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
