# main.py
from flask import jsonify, request

def save_task(request):
    try:
        data = request.get_json()
        return jsonify({"message": "received!", "data": data}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


