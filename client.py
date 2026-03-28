import hashlib
import hmac
import time
from typing import Any, Dict, Optional
from urllib.parse import urlencode

import requests

from bot.logging_config import setup_logger

BASE_URL = "https://testnet.binancefuture.com"
logger = setup_logger("client")


class BinanceClientError(Exception):
    pass


class BinanceClient:
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded",
        })

    def _sign(self, params: Dict[str, Any]) -> Dict[str, Any]:
        params["timestamp"] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def _get(self, endpoint: str, params: Optional[Dict] = None) -> Dict:
        url = f"{BASE_URL}{endpoint}"
        params = params or {}
        signed_params = self._sign(params)

        logger.debug(f"GET {url} | params: {self._safe_params(signed_params)}")

        try:
            response = self.session.get(url, params=signed_params, timeout=10)
            return self._handle_response(response)
        except requests.exceptions.ConnectionError:
            raise BinanceClientError("Network error: Could not connect to Binance Testnet.")
        except requests.exceptions.Timeout:
            raise BinanceClientError("Request timed out. Please try again.")

    def _post(self, endpoint: str, params: Dict[str, Any]) -> Dict:
        url = f"{BASE_URL}{endpoint}"
        signed_params = self._sign(params)

        logger.debug(f"POST {url} | params: {self._safe_params(signed_params)}")

        try:
            response = self.session.post(url, data=signed_params, timeout=10)
            return self._handle_response(response)
        except requests.exceptions.ConnectionError:
            raise BinanceClientError("Network error: Could not connect to Binance Testnet.")
        except requests.exceptions.Timeout:
            raise BinanceClientError("Request timed out. Please try again.")

    def _handle_response(self, response: requests.Response) -> Dict:
        logger.debug(f"Response [{response.status_code}]: {response.text}")
        try:
            data = response.json()
        except Exception:
            raise BinanceClientError(f"Invalid JSON response: {response.text}")

        if response.status_code != 200:
            code = data.get("code", "N/A")
            msg = data.get("msg", "Unknown error")
            logger.error(f"API Error {code}: {msg}")
            raise BinanceClientError(f"API Error [{code}]: {msg}")

        return data

    def _safe_params(self, params: Dict) -> Dict:
        """Remove sensitive fields from logs."""
        safe = dict(params)
        safe.pop("signature", None)
        return safe

    def get_account_info(self) -> Dict:
        return self._get("/fapi/v2/account")

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
        stop_price: Optional[float] = None,
        time_in_force: str = "GTC",
    ) -> Dict:
        params: Dict[str, Any] = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = time_in_force

        elif order_type == "STOP_MARKET":
            params["stopPrice"] = stop_price

        logger.info(f"Placing {order_type} {side} order | {symbol} | qty={quantity}"
                    + (f" | price={price}" if price else "")
                    + (f" | stopPrice={stop_price}" if stop_price else ""))

        return self._post("/fapi/v1/order", params)
