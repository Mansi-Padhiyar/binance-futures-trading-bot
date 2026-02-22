import argparse
from bot.client import BinanceFuturesClient
from bot.orders import OrderService
from bot.validators import *
from bot.logging_config import setup_logging

def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price", required=False)

    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)

        if args.type == "LIMIT":
            if not args.price:
                raise ValueError("Price required for LIMIT order")
            validate_price(args.price)

        client = BinanceFuturesClient()
        order_service = OrderService(client)

        response = order_service.create_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        print("\n=== ORDER SUCCESS ===")
        print("Order ID:", response.get("orderId"))
        print("Status:", response.get("status"))
        print("Executed Qty:", response.get("executedQty"))
        print("Avg Price:", response.get("avgPrice", "N/A"))

    except Exception as e:
        print("\n=== ORDER FAILED ===")
        print(str(e))

if __name__ == "__main__":
    main()