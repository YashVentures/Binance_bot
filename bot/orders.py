from typing import Optional
from .client import BinanceClient
from .logging_config import setup_logger

logger = setup_logger()


def place_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
    stop_price: Optional[float] = None,
) -> dict:
    if order_type == "MARKET":
        return client.place_market_order(symbol=symbol, side=side, quantity=quantity)
    elif order_type == "LIMIT":
        return client.place_limit_order(
            symbol=symbol, side=side, quantity=quantity, price=price
        )
    elif order_type == "STOP_LIMIT":
        return client.place_stop_limit_order(
            symbol=symbol, side=side, quantity=quantity, price=price, stop_price=stop_price
        )
    else:
        raise ValueError(f"Unsupported order type: {order_type}")
