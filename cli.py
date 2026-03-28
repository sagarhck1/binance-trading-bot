import argparse
import os
import sys

from dotenv import load_dotenv

from bot.client import BinanceClient, BinanceClientError
from bot.logging_config import setup_logger
from bot.orders import place_order, print_order_response, print_order_summary
from bot.validators import ValidationError, validate_all

load_dotenv()
logger = setup_logger("cli")


def get_credentials():
    api_key = os.getenv("BINANCE_API_KEY", "").strip()
    api_secret = os.getenv("BINANCE_API_SECRET", "").strip()

    if not api_key or not api_secret:
        print("\n❌ ERROR: API credentials not found.")
        print("   Set BINANCE_API_KEY and BINANCE_API_SECRET in your .env file.\n")
        sys.exit(1)

    return api_key, api_secret


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="trading_bot",
        description="Binance Futures Testnet Trading Bot",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Market BUY
  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

  # Limit SELL
  python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000

  # Stop-Market BUY (Bonus)
  python cli.py --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.001 --price 85000
        """,
    )

    parser.add_argument("--symbol",   required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side",     required=True, help="BUY or SELL")
    parser.add_argument("--type",     required=True, dest="order_type", help="MARKET | LIMIT | STOP_MARKET")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price",    required=False, default=None,
                        help="Price (required for LIMIT; stop price for STOP_MARKET)")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    # ── Validate inputs ───────────────────────────────────────────────
    try:
        symbol, side, order_type, quantity, price = validate_all(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
        )
    except ValidationError as e:
        logger.error(f"Validation error: {e}")
        print(f"\n❌ Validation Error: {e}\n")
        parser.print_help()
        sys.exit(1)

    # ── Show request summary ──────────────────────────────────────────
    print_order_summary(symbol, side, order_type, quantity, price)

    # ── Build client & place order ────────────────────────────────────
    api_key, api_secret = get_credentials()
    client = BinanceClient(api_key=api_key, api_secret=api_secret)

    try:
        response = place_order(
            client=client,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )
        print_order_response(response)

    except BinanceClientError as e:
        logger.error(f"Order placement failed: {e}")
        print(f"\n❌ Order Failed: {e}\n")
        sys.exit(1)

    except Exception as e:
        logger.exception(f"Unexpected error: {e}")
        print(f"\n❌ Unexpected Error: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
