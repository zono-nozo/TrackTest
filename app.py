import os
from flask import Flask, jsonify, request

app = Flask(__name__)

db = {
    "TaroYamada": {
        "password": "PaSSwd4TY",
        "nickname": "たろー",
        "comment": "僕は元気です"
    }
}

@app.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()

    user_id = data.get("user_id")
    password = data.get("password")
    nickname = data.get("nickname")
    comment = data.get("comment")

    if not user_id or not password:
        return jsonify({
            "message": "Account creation failed",
            "cause": "Required user_id and password"
            }), 400

    # 長さチェック1
    if len(user_id) < 6 or len(user_id) > 20:
        return jsonify({
            "message": "Account creation failed",
            "cause": "Input length is incorrect"
            }), 400

    # 長さチェック2
    if len(password) < 8 or len(password) > 20:
        return jsonify({
            "message": "Account creation failed",
            "cause": "Input length is incorrect"
            }), 400

    # 文字種チェック
    # if :
    #     return jsonify({
    #         "message": "Account creation failed",
    #         "cause": "Incorrect character pattern"
    #         }), 400

    # 同じユーザーidがあるか
    if user_id in db:
        return jsonify({
            "message": "Account creation failed",
            "cause": "Already same user_id is used"
            }), 400

    # 成功
    db[user_id] = {
        "password": password,
        "nickname": nickname,
        "comment": comment
    }

    return jsonify({
        "message": "Account successfully created",
        "user": {
            "user_id": user_id,
            "nickname": nickname
        }
        }), 200

# @app.route('/users/{user_id}', methods=['GET'])
# def get_user():
#     # ユーザー情報がない場合
#     if user_id :
#         return jsonify({{
#             "message":"No user found"
#             }}), 404
    
#     # 成功1
#     return jsonify({
#         "message": "User details by user_id",
#         "user": {
#             "user_id": "TaroYamada",
#             "nickname": "たろー",
#             "comment": "僕は元気です"
#         }
#         }), 200

# @app.route('/users/{user_id}', methods=['PATCH'])
# def update_user():
#     return

# @app.route('/close', methods=['POST'])
# def delete_user():
#     return

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(debug=True, host='0.0.0.0', port=port)