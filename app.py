
from flask import Flask, request, jsonify, abort
from datetime import datetime

app = Flask(__name__)

ads = {}
current_id = 1


@app.route("/ads", methods=["POST"])
def create_ad():
    global current_id
    data = request.json

    if not data or not all(k in data for k in ("title", "description", "owner")):
        abort(400, description="Необходимо указать title, description и owner")

    ad = {
        "id": current_id,
        "title": data["title"],
        "description": data["description"],
        "owner": data["owner"],
        "created_at": datetime.utcnow().isoformat()
    }

    ads[current_id] = ad
    current_id += 1

    return jsonify(ad), 201


@app.route("/ads/<int:ad_id>", methods=["GET"])
def get_ad(ad_id):
    ad = ads.get(ad_id)
    if not ad:
        abort(404, description="Объявление не найдено")
    return jsonify(ad)


@app.route("/ads/<int:ad_id>", methods=["PUT"])
def update_ad(ad_id):
    ad = ads.get(ad_id)
    if not ad:
        abort(404, description="Объявление не найдено")

    data = request.json
    for field in ("title", "description", "owner"):
        if field in data:
            ad[field] = data[field]

    return jsonify(ad)


@app.route("/ads/<int:ad_id>", methods=["DELETE"])
def delete_ad(ad_id):
    if ad_id not in ads:
        abort(404, description="Объявление не найдено")

    del ads[ad_id]
    return jsonify({"message": "Объявление удалено"})


if __name__ == "__main__":
    app.run(debug=True)
