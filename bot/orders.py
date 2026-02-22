import logging

class OrderService:
    def __init__(self, client):
        self.client = client

    def create_order(self, symbol, side, order_type, quantity, price=None):
        try:
            logging.info(f"Placing order: {symbol}, {side}, {order_type}, {quantity}, {price}")

            params = {
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "quantity": quantity
            }

            if order_type == "LIMIT":
                params["price"] = price
                params["timeInForce"] = "GTC"

            response = self.client.place_order(**params)
            print("DEBUG RESPONSE:", response)

            logging.info(f"Order Response: {response}")
            return response

        except Exception as e:
            logging.error(f"Order failed: {str(e)}")
            raise