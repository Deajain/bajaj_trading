import unittest
from app import create_app

class OrderTests(unittest.TestCase):

    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()

    def test_market_order(self):
        response = self.client.post("/api/v1/orders", json={
            "symbol": "TCS",
            "orderType": "BUY",
            "orderStyle": "MARKET",
            "quantity": 5
        })
        self.assertEqual(response.status_code, 201)

if __name__ == "__main__":
    unittest.main()
