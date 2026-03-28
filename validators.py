from typing import Optional


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_MARKET"}


class ValidationError(Exception):
    pass


def validate_symbol(symbol: str) -> str:
    symbol = symbol.strip().upper()
    if not symbol or not symbol.isalnum():
        raise ValidationError(f"Invalid symbol '{symbol}'. Use format like BTCUSDT.")
    return symbol


def validate_side(side: str) -> str:
    side = side.strip().upper()
    if side not in VALID_SIDES:
        raise ValidationError(f"Invalid side '{side}'. Must be one of: {', '.join(VALID_SIDES)}")
    return side


def validate_order_type(order_type: str) -> str:
    order_type = order_type.strip().upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValidationError(f"Invalid order type '{order_type}'. Must be one of: {', '.join(VALID_ORDER_TYPES)}")
    return order_type


def validate_quantity(quantity: str) -> float:
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValidationError("Quantity must be greater than 0.")
        return qty
    except ValueError:
        raise ValidationError(f"Invalid quantity '{quantity}'. Must be a positive number.")


def validate_price(price: Optional[str], order_type: str) -> Optional[float]:
    if order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders.")
        try:
            p = float(price)
            if p <= 0:
                raise ValidationError("Price must be greater than 0.")
            return p
        except ValueError:
            raise ValidationError(f"Invalid price '{price}'. Must be a positive number.")
    elif order_type == "STOP_MARKET":
        if price is None:
            raise ValidationError("Stop price is required for STOP_MARKET orders.")
        try:
            p = float(price)
            if p <= 0:
                raise ValidationError("Stop price must be greater than 0.")
            return p
        except ValueError:
            raise ValidationError(f"Invalid stop price '{price}'. Must be a positive number.")
    return None


def validate_all(symbol: str, side: str, order_type: str, quantity: str, price: Optional[str] = None):
    """Validate all inputs and return cleaned values."""
    clean_symbol = validate_symbol(symbol)
    clean_side = validate_side(side)
    clean_order_type = validate_order_type(order_type)
    clean_quantity = validate_quantity(quantity)
    clean_price = validate_price(price, clean_order_type)
    return clean_symbol, clean_side, clean_order_type, clean_quantity, clean_price
