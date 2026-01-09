from flask import Flask
from controllers.instruments_api import instruments_bp
from controllers.orders_api import orders_bp
from controllers.trades_api import trades_bp
from controllers.portfolio_api import portfolio_bp
from common.logger import setup_logging

def create_app():
    app = Flask(__name__)
    setup_logging()

    app.register_blueprint(instruments_bp)
    app.register_blueprint(orders_bp)
    app.register_blueprint(trades_bp)
    app.register_blueprint(portfolio_bp)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
