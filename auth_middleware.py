from functools import wraps
from flask import request, jsonify
import base64

VALID_USERNAME = "fruits_admin"
VALID_PASSWORD = "fruits@123"

# Token store (moved here so both login and middleware share it)
_VALID_TOKENS = set()

def add_valid_token(token: str):
    """Add a token to the in-memory valid token store."""
    if token:
        _VALID_TOKENS.add(token.strip())

def is_valid_token(token: str) -> bool:
    return token and token.strip() in _VALID_TOKENS

def basic_auth_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return jsonify({"status": 401, "message": "Missing Authorization header"}), 401, {"WWW-Authenticate": 'Basic realm="Login Required"'}

        try:
            # Basic auth (username:password)
            if auth_header.startswith("Basic "):
                encoded_credentials = auth_header.split(" ", 1)[1]
                decoded_credentials = base64.b64decode(encoded_credentials).decode("utf-8")
                username, password = decoded_credentials.split(":", 1)

                if username != VALID_USERNAME or password != VALID_PASSWORD:
                    return jsonify({"status": 401, "message": "Invalid username or password"}), 401, {"WWW-Authenticate": 'Basic realm="Login Required"'}

                return f(*args, **kwargs)

            # Bearer token
            elif auth_header.startswith("Bearer "):
                token = auth_header.split(" ", 1)[1].strip()
                if not is_valid_token(token):
                    return jsonify({"status": 401, "message": "Invalid token"}), 401
                return f(*args, **kwargs)

            # Unsupported scheme
            else:
                return jsonify({"status": 401, "message": "Invalid Authorization format"}), 401, {"WWW-Authenticate": 'Basic realm="Login Required"'}

        except Exception:
            return jsonify({"status": 401, "message": "Invalid Authorization format"}), 401, {"WWW-Authenticate": 'Basic realm="Login Required"'}

    return decorated
