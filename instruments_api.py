from flask import Blueprint, jsonify
from services.instruments_service import list_instruments

instruments_bp = Blueprint("instruments", __name__, url_prefix="/api/v1")

@instruments_bp.route("/instruments", methods=["GET"])
def fetch_instruments():
    return jsonify(list_instruments()), 200
