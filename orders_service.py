import uuid
import logging
from datetime import datetime
from storage.memory_store import (
    orders_data, trades_data, portfolio_data, available_instruments
)

logger = logging.getLogger(__name__)

def execute_order(payload):
    if payload.get("quantity", 0) <= 0:
        raise ValueError("Quantity must be greater than zero")

    if payload["orderStyle"] == "LIMIT" and "price" not in payload:
        raise ValueError("Limit order requires price")

    instrument = next(
        (i for i in available_instruments if i["symbol"] == payload["symbol"]),
        None
    )

    if not instrument:
        raise LookupError("Invalid trading symbol")

    execution_price = payload.get(
        "price", instrument["lastTradedPrice"]
    )

    order_id = str(uuid.uuid4())

    order_record = {
        "orderId": order_id,
        "symbol": payload["symbol"],
        "orderType": payload["orderType"],
        "orderStyle": payload["orderStyle"],
        "quantity": payload["quantity"],
        "price": execution_price,
        "status": "EXECUTED",
        "createdAt": datetime.utcnow().isoformat()
    }

    orders_data[order_id] = order_record

    trade_record = {
        "tradeId": str(uuid.uuid4()),
        "orderId": order_id,
        "symbol": payload["symbol"],
        "quantity": payload["quantity"],
        "price": execution_price,
        "executedAt": datetime.utcnow().isoformat()
    }

    trades_data.append(trade_record)

    holding = portfolio_data.get(payload["symbol"], {
        "symbol": payload["symbol"],
        "quantity": 0,
        "averagePrice": 0.0
    })

    new_qty = holding["quantity"] + payload["quantity"]
    holding["averagePrice"] = (
        (holding["averagePrice"] * holding["quantity"] +
         execution_price * payload["quantity"]) / new_qty
    )

    holding["quantity"] = new_qty
    holding["currentValue"] = new_qty * execution_price

    portfolio_data[payload["symbol"]] = holding

    logger.info(f"Order executed: {order_id}")

    return order_record

def get_order(order_id):
    return orders_data.get(order_id)
