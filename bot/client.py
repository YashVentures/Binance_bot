import os
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import setup_logger

load_dotenv()

logger = setup_logger()

class BinanceClient:
    def __init__(self, api_key: str = None, api_secret: str = None):
        self.api_key = api_key or os.getenv("API_KEY")
        self.api_secret = api_secret or os.getenv("API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError("API_KEY and API_SECRET must be set in .env or passed directly.")

        self.client = Client(
            api_key=self.api_key,
            api_secret=self.api_secret,
            testnet=True,
        )
        logger.info("BinanceClient initialized (Futures Testnet)")

    def place_market_order(self, symbol: str, side: str, quantity: float) -> dict:
        logger.info(f"Request: MARKET {side} {symbol} qty={quantity}")
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity,
            )
            logger.info(
                f"Response: orderId={response.get('orderId')} status={response.get('status')}"
            )
            return response
        except BinanceAPIException as e:
            logger.error(f"BinanceAPIException on MARKET order: {e}")
            raise
        except BinanceRequestException as e:
            logger.error(f"BinanceRequestException on MARKET order: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error on MARKET order: {e}")
            raise

    def place_limit_order(
        self, symbol: str, side: str, quantity: float, price: float
    ) -> dict:
        logger.info(
            f"Request: LIMIT {side} {symbol} qty={quantity} price={price}"
        )
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC",
            )
            logger.info(
                f"Response: orderId={response.get('orderId')} status={response.get('status')}"
            )
            return response
        except BinanceAPIException as e:
            logger.error(f"BinanceAPIException on LIMIT order: {e}")
            raise
        except BinanceRequestException as e:
            logger.error(f"BinanceRequestException on LIMIT order: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error on LIMIT order: {e}")
            raise

    def place_stop_limit_order(
        self, symbol: str, side: str, quantity: float, price: float, stop_price: float
    ) -> dict:
        logger.info(
            f"Request: STOP_LIMIT {side} {symbol} qty={quantity} price={price} stopPrice={stop_price}"
        )
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC",
            )
            logger.info(
                f"Response: orderId={response.get('orderId')} status={response.get('status')}"
            )
            return response
        except BinanceAPIException as e:
            logger.error(f"BinanceAPIException on STOP_LIMIT order: {e}")
            raise
        except BinanceRequestException as e:
            logger.error(f"BinanceRequestException on STOP_LIMIT order: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error on STOP_LIMIT order: {e}")
            raise
