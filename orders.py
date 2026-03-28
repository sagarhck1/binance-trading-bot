from typing import Optional

from bot.client import BinanceClient, BinanceClientError
from bot.logging_config import setup_logger

logger = setup_logger("orders")


def place_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> dict:
    """
    Place a futures order and return the response dict.
    Raises BinanceClientError on API failure.
    """
    kwargs = dict(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
    )

    if order_type == "LIMIT":
        kwargs["price"] = price
    elif order_type == "STOP_MARKET":
        kwargs["stop_price"] = price

    try:
        response = client.place_order(**kwargs)
        logger.info(f"Order placed successfully | orderId={response.get('orderId')} | status={response.get('status')}")
        return response
    except BinanceClientError as e:
        logger.error(f"Order failed: {e}")
        raise


def print_order_summary(symbol: str, side: str, order_type: str, quantity: float, price: Optional[float]):
    """Print the order request summary before placing."""
    print("\n" + "=" * 50)
    print("         ORDER REQUEST SUMMARY")
    print("=" * 50)
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Type       : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price:
        label = "Stop Price" if order_type == "STOP_MARKET" else "Price"
        print(f"  {label:<11}: {price}")
    print("=" * 50)


def print_order_response(response: dict):
    """Print the order response details."""
    print("\n" + "=" * 50)
    print("         ORDER RESPONSE")
    print("=" * 50)
    print(f"  Order ID   : {response.get('orderId', 'N/A')}")
    print(f"  Symbol     : {response.get('symbol', 'N/A')}")
    print(f"  Status     : {response.get('status', 'N/A')}")
    print(f"  Side       : {response.get('side', 'N/A')}")
    print(f"  Type       : {response.get('type', 'N/A')}")
    print(f"  Qty        : {response.get('origQty', 'N/A')}")
    print(f"  Executed   : {response.get('executedQty', 'N/A')}")
    avg_price = response.get('avgPrice') or response.get('price', 'N/A')
    print(f"  Avg Price  : {avg_price}")
    print("=" * 50)
    print("  ✅ Order placed SUCCESSFULLY!")
    print("=" * 50 + "\n")
