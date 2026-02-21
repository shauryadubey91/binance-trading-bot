from bot.logging_config import setup_logging
import argparse
from bot.orders import OrderManager


def main():
    # start logging
    setup_logging()

    parser = argparse.ArgumentParser(description="Trading Bot CLI")

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    manager = OrderManager()

    if args.type == "MARKET":
        result = manager.place_market_order(
            args.symbol,
            args.side,
            args.quantity
        )
    else:
        if not args.price:
            print("LIMIT order needs price")
            return

        result = manager.place_limit_order(
            args.symbol,
            args.side,
            args.quantity,
            args.price
        )

    # clean output
    print("\n===== ORDER RESULT =====")

    if result:
        print("Order Success")
        print("Order ID:", result.get("orderId"))
        print("Status:", result.get("status"))
    else:
        print("Order Failed")


if __name__ == "__main__":
    main()