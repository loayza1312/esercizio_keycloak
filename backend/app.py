from flask import Flask, request, jsonify
from flask_cors import CORS
from auth import require_auth, require_role

app = Flask(__name__)
CORS(app)

shopping_list = []
counter = 1

@app.route("/items", methods=["GET"])
@require_auth
def get_items():
    return jsonify({"items": shopping_list})

@app.route("/items", methods=["POST"])
@require_auth
@require_role("user_plus")
def add_item():
    global counter
    data = request.get_json()
    item = data.get("item", "").strip()

    if not item:
        return jsonify({"error": "Item non può essere vuoto"}), 400

    nuovo = {"id": counter, "nome": item}
    shopping_list.append(nuovo)
    counter += 1

    return jsonify({"items": shopping_list}), 201

@app.route("/items/<int:item_id>", methods=["DELETE"])
@require_auth
@require_role("user_plus")
def delete_item(item_id):
    global shopping_list
    shopping_list = [i for i in shopping_list if i["id"] != item_id]
    return '', 204

if __name__ == "__main__":
    app.run(debug=True, port=5000)