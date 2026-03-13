from typing import Optional


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_LIMIT"}


def validate_symbol(symbol: str) -> str:
    symbol = symbol.strip().upper()
    if not symbol or not symbol.isalpha():
        raise ValueError(f"Invalid symbol: '{symbol}'. Expected format: BTCUSDT, ETHUSDT, etc.")
    return symbol


def validate_side(side: str) -> str:
    side = side.strip().upper()
    if side not in VALID_SIDES:
        raise ValueError(f"Invalid side: '{side}'. Allowed values: {', '.join(VALID_SIDES)}")
    return side


def validate_order_type(order_type: str) -> str:
    order_type = order_type.strip().upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(
            f"Invalid order type: '{order_type}'. Allowed values: {', '.join(VALID_ORDER_TYPES)}"
        )
    return order_type


def validate_quantity(quantity: str) -> float:
    try:
        qty = float(quantity)
    except (TypeError, ValueError):
        raise ValueError(f"Invalid quantity: '{quantity}'. Must be a positive number.")
    if qty <= 0:
        raise ValueError(f"Invalid quantity: '{quantity}'. Must be greater than zero.")
    return qty


def validate_price(price: Optional[str], order_type: str) -> Optional[float]:
    if order_type in ("LIMIT", "STOP_LIMIT"):
        if price is None:
            raise ValueError(f"Price is required for {order_type} orders.")
        try:
            p = float(price)
        except (TypeError, ValueError):
            raise ValueError(f"Invalid price: '{price}'. Must be a positive number.")
        if p <= 0:
            raise ValueError(f"Invalid price: '{price}'. Must be greater than zero.")
        return p
    return None


def validate_stop_price(stop_price: Optional[str], order_type: str) -> Optional[float]:
    if order_type == "STOP_LIMIT":
        if stop_price is None:
            raise ValueError("Stop price (--stop-price) is required for STOP_LIMIT orders.")
        try:
            sp = float(stop_price)
        except (TypeError, ValueError):
            raise ValueError(f"Invalid stop price: '{stop_price}'. Must be a positive number.")
        if sp <= 0:
            raise ValueError(f"Invalid stop price: '{stop_price}'. Must be greater than zero.")
        return sp
    return None


def validate_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: str,
    price: Optional[str] = None,
    stop_price: Optional[str] = None,
) -> dict:
    ot = order_type.strip().upper()
    return {
        "symbol": validate_symbol(symbol),
        "side": validate_side(side),
        "order_type": validate_order_type(order_type),
        "quantity": validate_quantity(quantity),
        "price": validate_price(price, ot),
        "stop_price": validate_stop_price(stop_price, ot),
    }
