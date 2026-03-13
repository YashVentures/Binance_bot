"""Quick diagnostic to identify API connection issues."""
import os
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

print(f"API_KEY loaded:    {'YES' if API_KEY else 'NO'} ({API_KEY[:8]}...)" if API_KEY else "API_KEY: NOT FOUND")
print(f"API_SECRET loaded: {'YES' if API_SECRET else 'NO'}")

client = Client(api_key=API_KEY, api_secret=API_SECRET, testnet=True)

print(f"\nFUTURES_URL in use: {client.FUTURES_URL}")

# Test 1: Check server time vs local time
try:
    server_time = client.futures_time()
    import time
    local_time = int(time.time() * 1000)
    diff = abs(server_time["serverTime"] - local_time)
    print(f"\nServer time: {server_time['serverTime']}")
    print(f"Local time:  {local_time}")
    print(f"Difference:  {diff} ms {'<-- OK' if diff < 1000 else '<-- PROBLEM: clock skew too large!'}")
except Exception as e:
    print(f"\nCould not reach futures testnet: {e}")

# Test 2: Try account info (requires valid futures testnet key)
try:
    account = client.futures_account()
    print(f"\nAccount access: OK (totalWalletBalance={account.get('totalWalletBalance')})")
except BinanceAPIException as e:
    print(f"\nAccount access FAILED: {e}")
    if e.code == -2015:
        print("\n>>> Keys are invalid for the Futures Testnet.")
        print(">>> Make sure you generated keys from https://testnet.binancefuture.com")
        print(">>> NOT from https://testnet.binance.vision (that is Spot testnet)")
