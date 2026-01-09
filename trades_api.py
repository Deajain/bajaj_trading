from flask import Blueprint, jsonify
from services.trades_service import list_trades

trades_bp = Blueprint("trades", __name__, url_prefix="/api/v1")

@trades_bp.route("/trades", methods=["GET"])
def fetch_trades():
    return jsonify(list_trades()), 200
