from flask import Blueprint, request, jsonify
from services.orders_service import execute_order, get_order
from common.errors import error_response

orders_bp = Blueprint("orders", __name__, url_prefix="/api/v1")

@orders_bp.route("/orders", methods=["POST"])
def place_order():
    try:
        result = execute_order(request.json)
        return jsonify(result), 201
    except ValueError as e:
        return error_response(str(e), 400)
    except LookupError as e:
        return error_response(str(e), 404)

@orders_bp.route("/orders/<order_id>", methods=["GET"])
def fetch_order(order_id):
    order = get_order(order_id)
    if not order:
        return error_response("Order not found", 404)
    return jsonify(order), 200
