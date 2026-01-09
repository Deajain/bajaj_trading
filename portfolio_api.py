from flask import Blueprint, jsonify
from services.portfolio_service import get_portfolio

portfolio_bp = Blueprint("portfolio", __name__, url_prefix="/api/v1")

@portfolio_bp.route("/portfolio", methods=["GET"])
def fetch_portfolio():
    return jsonify(get_portfolio()), 200
