import argparse
import sys
from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.validators import validate_inputs
from bot.client import BinanceClient
from bot.orders import place_order
from bot.logging_config import setup_logger

logger = setup_logger()


def print_separator():
    print("=" * 24)


def print_order_request(symbol, side, order_type, quantity, price=None, stop_price=None):
    print_separator()
    print("Order Request")
    print_separator()
    print(f"\nSymbol:     {symbol}")
    print(f"Side:       {side}")
    print(f"Type:       {order_type}")
    print(f"Quantity:   {quantity}")
    if price is not None:
        print(f"Price:      {price}")
    if stop_price is not None:
        print(f"Stop Price: {stop_price}")
    print("\nPlacing order...\n")


def print_order_response(response: dict):
    avg_price = response.get("avgPrice") or response.get("price", "N/A")
    print_separator()
    print("Order Response")
    print_separator()
    print(f"\nOrder ID:           {response.get('orderId')}")
    print(f"Status:             {response.get('status')}")
    print(f"Executed Quantity:  {response.get('executedQty')}")
    print(f"Average Price:      {avg_price}")
    print("\nSUCCESS\n")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot",
    )
    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument(
        "--side", required=True, choices=["BUY", "SELL"], help="Order side: BUY or SELL"
    )
    parser.add_argument(
        "--type",
        dest="order_type",
        required=True,
        choices=["MARKET", "LIMIT", "STOP_LIMIT"],
        help="Order type: MARKET, LIMIT, or STOP_LIMIT",
    )
    parser.add_argument("--quantity", required=True, help="Order quantity, e.g. 0.01")
    parser.add_argument(
        "--price", default=None, help="Limit price (required for LIMIT and STOP_LIMIT orders)"
    )
    parser.add_argument(
        "--stop-price", dest="stop_price", default=None,
        help="Stop trigger price (required for STOP_LIMIT orders)"
    )
    return parser.parse_args()


def main():
    args = parse_args()

    try:
        params = validate_inputs(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price,
        )
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        print(f"\nValidation Error: {e}\n")
        sys.exit(1)

    print_order_request(
        symbol=params["symbol"],
        side=params["side"],
        order_type=params["order_type"],
        quantity=params["quantity"],
        price=params.get("price"),
        stop_price=params.get("stop_price"),
    )

    try:
        client = BinanceClient()
        response = place_order(
            client=client,
            symbol=params["symbol"],
            side=params["side"],
            order_type=params["order_type"],
            quantity=params["quantity"],
            price=params.get("price"),
            stop_price=params.get("stop_price"),
        )
        print_order_response(response)
    except BinanceAPIException as e:
        logger.error(f"Binance API error: {e}")
        print(f"\nBinance API Error: {e.message}\n")
        sys.exit(1)
    except BinanceRequestException as e:
        logger.error(f"Network/request error: {e}")
        print(f"\nNetwork Error: {e}\n")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        print(f"\nError: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
