from flask import jsonify

def error_response(message, status):
    return jsonify({"message": message}), status
