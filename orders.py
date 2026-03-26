from bot.client import BinanceClient
import logging
import math


class OrderManager:

    def __init__(self):
        self.client = BinanceClient().get_client()

    def get_price(self, symbol):
        ticker = self.client.futures_symbol_ticker(symbol=symbol)
        return float(ticker["price"])

    def calculate_min_qty(self, symbol, min_notional=100):
        price = self.get_price(symbol)
        qty = min_notional / price

        # round quantity professional way
        qty = math.ceil(qty * 1000) / 1000
        return qty

    def place_market_order(self, symbol, side, quantity=None):

        try:
            if quantity is None:
                quantity = self.calculate_min_qty(symbol)

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logging.info("Market order placed")
            print(f"Auto Quantity Used: {quantity}")
            return order

        except Exception as e:
            logging.error(f"Market order failed: {e}")
            print("Market order failed:")
            print(e)
            return None

    def place_limit_order(self, symbol, side, price, quantity=None):

        try:
            if quantity is None:
                quantity = self.calculate_min_qty(symbol)

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logging.info("Limit order placed")
            print(f"Auto Quantity Used: {quantity}")
            return order

        except Exception as e:
            logging.error(f"Limit order failed: {e}")
            print("Limit order failed:")
            print(e)
            return None