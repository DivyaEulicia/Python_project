from flask import Flask, jsonify, request


app = Flask(__name__)

users = {
    1: {"name": "Alice", "age": 30, "role": "admin", "department": "HR", "email": "alice@abc.com"},
    2: {"name": "Bob", "age": 25, "role": "user", "department": "IT", "email": "bob@abc.com"},
    3: {"name": "Charlie", "age": 28, "role": "user", "department": "Finance", "email": "charlie@abc.com"},
    4: {"name": "Diana", "age": 32, "role": "admin", "department": "IT", "email": "diana@abc.com"},
}

@app.route('/users', methods=['GET'])
def get_users():
    names = []
    for key,user_dict in users.items():
        names.append(user_dict["name"])
    return jsonify(names)

@app.route('/users/<int:user_id>', methods=['GET'])
def get_specific_user(user_id):
    specific_user = users.get(user_id)
    if specific_user is not None:
        return jsonify(specific_user), 200
    else:
        return jsonify({"error": "User not present"}), 400

@app.route('/addusers', methods=['POST'])
def add_users():
    data = request.get_json()
    user_id = max(users.keys()) + 1
    if not data:
        return jsonify({"error": "Data is empty"}), 400
#    if ["name", "age", "role", "department", "email"] not in data:
#        return jsonify({"error": "Data mismatch"}), 400
    users[user_id] = data
    return jsonify(users[user_id]), 201

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5001)