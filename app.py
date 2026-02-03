from flask import Flask, request, jsonify
from fruits import fruits_bp, fruits_storage
from auth_middleware import basic_auth_required, add_valid_token
import uuid

app = Flask(__name__)


@app.route("/", methods=["GET"])
@basic_auth_required
def home():
    return "Fruits API is running"

@app.route("/auth/login", methods=["POST"])
def login():
    data = request.get_json()

    if data and data.get("username") == "fruits_admin" and data.get("password") == "fruits@123":
        token = str(uuid.uuid4())
        # register token with middleware store
        add_valid_token(token)

        resp = {
            "status": 200,
            "message": "Token generated successfully",
            "token": token,
            "bearer": f"Bearer {token}"
        }

        # Optionally include fruits in the login response for quick checks
        if data.get("include_fruits"):
            resp["fruits"] = fruits_storage

        return jsonify(resp), 200

    return jsonify({
        "status": 401,
        "message": "Invalid credentials"
    }), 401

# Blueprint route registration (acts like @app.route for fruits)
app.register_blueprint(fruits_bp, url_prefix="/api")


@app.route("/auth/fruits", methods=["GET"])
@basic_auth_required
def auth_fruits():
    """Return fruits directly under /auth for quick checks after login."""
    return jsonify({"status": 200, "message": "Fruits fetched successfully", "data": fruits_storage}), 200

if __name__ == "__main__":
    app.run(debug=True)
