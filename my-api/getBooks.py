from flask import Flask, jsonify

app = Flask(__name__)

# Sample data
users = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"},
    {"id": 3, "name": "Charlie", "email": "charlie@example.com"},
]

@app.route("/users", methods=["GET"])
def get_all_users():
    """Returns a list of all users."""
    return jsonify(users)

@app.route("/users/<int:user_id>", methods=["GET"])
def get_user_by_id(user_id):
    """Returns a single user by ID."""
    user = next((u for u in users if u["id"] == user_id), None)
    if user:
        return jsonify(user)
    else:
        return jsonify({"message": "User not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)