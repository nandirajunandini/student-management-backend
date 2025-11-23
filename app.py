from flask import Flask, request, jsonify
from flask_cors import CORS
from controllers import student_controller
import bcrypt
import jwt
from functools import wraps
from database import db_cursor

app = Flask(__name__)
CORS(app, supports_credentials=True, allow_headers=["Content-Type", "Authorization"])

# -----------------------------
# JWT CONFIG
# -----------------------------
JWT_SECRET = "supersecretkey123"
JWT_ALGORITHM = "HS256"

# -----------------------------
# JWT DECORATOR
# -----------------------------
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return jsonify({"error": "Token missing"}), 401

        token = auth_header.split(" ")[1]
        try:
            payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        except jwt.InvalidTokenError:
            return jsonify({"error": "Invalid token"}), 401

        request.user = payload
        return f(*args, **kwargs)
    return decorated

# -----------------------------
# LOGIN ROUTE
# -----------------------------
@app.route("/api/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    with db_cursor() as cur:
        cur.execute("SELECT username, password_hash, role FROM users WHERE email=%s", (email,))
        user = cur.fetchone()

    if not user:
        return jsonify({"error": "Invalid email or password"}), 401

    stored_hash = user['password_hash'].encode('utf-8')
    if not bcrypt.checkpw(password.encode('utf-8'), stored_hash):
        return jsonify({"error": "Invalid email or password"}), 401

    # --- Non-expiring JWT token ---
    payload = {
        "username": user['username'],
        "role": user['role']
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

    return jsonify({"token": token, "role": user['role']})

# -----------------------------
# STUDENT ROUTES
# -----------------------------
@app.route("/api/students/", methods=["POST"])
@token_required
def add_student():
    if request.user['role'] != "admin":
        return jsonify({"error": "Unauthorized"}), 403
    return student_controller.handle_add_student()

@app.route("/api/students/", methods=["GET"])
@token_required
def get_students():
    return student_controller.handle_get_students()

@app.route("/api/students/<int:student_id>", methods=["GET"])
@token_required
def get_student(student_id):
    return student_controller.handle_get_student(student_id)

@app.route("/api/students/<int:student_id>", methods=["PUT"])
@token_required
def update_student(student_id):
    if request.user['role'] != "admin":
        return jsonify({"error": "Unauthorized"}), 403
    return student_controller.handle_update_student(student_id)

@app.route("/api/students/<int:student_id>", methods=["DELETE"])
@token_required
def delete_student(student_id):
    if request.user['role'] != "admin":
        return jsonify({"error": "Unauthorized"}), 403
    return student_controller.handle_delete_student(student_id)

# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
