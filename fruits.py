from flask import Blueprint, jsonify, request
from auth_middleware import basic_auth_required

fruits_bp = Blueprint("fruits", __name__)

fruits_storage = [
    {"id": 1, "name": "Apple", "data": {"color": "Red", "price": 3}},
    {"id": 2, "name": "Banana", "data": {"color": "Yellow", "price": 1}},
    {"id": 3, "name": "Mango", "data": {"color": "Orange", "price": 2.5}},
]

@fruits_bp.route("/fruits", methods=["GET"])
@basic_auth_required
def get_all_fruits():
    return jsonify({
        "status": 200,
        "message": "All fruits fetched successfully",
        "data": fruits_storage
    })

@fruits_bp.route("/fruits", methods=["POST"])
@basic_auth_required
def create_fruit():
    data = request.get_json()

    if not data or "name" not in data or "data" not in data:
        return jsonify({
            "status": 400,
            "message": "Invalid payload"
        }), 400

    new_id = max(f["id"] for f in fruits_storage) + 1
    data["id"] = new_id
    fruits_storage.append(data)

    return jsonify({
        "status": 200,
        "message": "Fruit created successfully",
        "data": data
    })

@fruits_bp.route("/fruits/<int:fruit_id>", methods=["GET"])
@basic_auth_required
def get_fruit_by_id(fruit_id):
    fruit = next((f for f in fruits_storage if f["id"] == fruit_id), None)
    if not fruit:
        return jsonify({
            "status": 404,
            "message": f"Fruit with id {fruit_id} not found"
        }), 404

    return jsonify({
        "status": 200,
        "message": "Fruit fetched successfully",
        "data": fruit
    })

@fruits_bp.route("/fruits/<int:fruit_id>", methods=["PUT"])
@basic_auth_required
def update_fruit(fruit_id):
    data = request.get_json()
    fruit = next((f for f in fruits_storage if f["id"] == fruit_id), None)

    if not fruit:
        return jsonify({
            "status": 404,
            "message": f"Fruit with id {fruit_id} not found"
        }), 404

    fruit.update(data)

    return jsonify({
        "status": 200,
        "message": "Fruit updated successfully",
        "data": fruit
    })

@fruits_bp.route("/fruits/<int:fruit_id>", methods=["DELETE"])
@basic_auth_required
def delete_fruit(fruit_id):
    fruit = next((f for f in fruits_storage if f["id"] == fruit_id), None)

    if not fruit:
        return jsonify({
            "status": 404,
            "message": f"Fruit with id {fruit_id} not found"
        }), 404

    fruits_storage.remove(fruit)

    return jsonify({
        "status": 200,
        "message": "Fruit deleted successfully"
    })
