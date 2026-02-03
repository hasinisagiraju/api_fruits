from flask import Blueprint, request, jsonify
import uuid

auth_bp = Blueprint('auth', __name__)

VALID_TOKENS = set()

@auth_bp.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()

    if data and data.get("username") == "admin" and data.get("password") == "admin123":
        token = str(uuid.uuid4())
        VALID_TOKENS.add(token)

        return jsonify({
            "status": 200,
            "message": "Token generated successfully",
            "token": token
        }), 200

    return jsonify({
        "status": 401,
        "message": "Invalid credentials"
    }), 401

