# Binance Futures Testnet Trading Bot

A Python CLI application to place Market, Limit, and Stop-Limit orders on the Binance Futures Testnet (USDT-M).

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API connection & order methods
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging setup
│
├── cli.py                 # CLI entry point
├── diagnose.py            # Connection diagnostic tool
├── requirements.txt
├── README.md
└── bot.log                # Generated at runtime
```

## Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd trading_bot
```

### 2. Create and activate a virtual environment (recommended)

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the `trading_bot/` directory:

```
API_KEY=your_api_key
API_SECRET=your_api_secret
```

> **Important:** Get your Testnet API keys from **https://testnet.binancefuture.com** (Futures Testnet).
> Keys from `binance.com` or `testnet.binance.vision` (Spot Testnet) will **not** work.

---

## Usage

### Market Order

Executes immediately at the current market price.

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Limit Order

Executes when price reaches the specified value.

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 75000
```

### Stop-Limit Order *(Bonus)*

Triggers a limit order when the stop price is reached.

```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.01 --price 74500 --stop-price 75000
```

---

## CLI Parameters

| Parameter      | Required          | Description                                          |
|----------------|-------------------|------------------------------------------------------|
| `--symbol`     | Yes               | Trading pair (e.g. `BTCUSDT`, `ETHUSDT`)             |
| `--side`       | Yes               | `BUY` or `SELL`                                      |
| `--type`       | Yes               | `MARKET`, `LIMIT`, or `STOP_LIMIT`                   |
| `--quantity`   | Yes               | Order quantity (e.g. `0.01`)                         |
| `--price`      | LIMIT / STOP_LIMIT | Limit execution price                               |
| `--stop-price` | STOP_LIMIT only   | Trigger price that activates the limit order         |

---

## Example Output

```
========================
Order Request
========================

Symbol:     BTCUSDT
Side:       BUY
Type:       MARKET
Quantity:   0.01

Placing order...

========================
Order Response
========================

Order ID:           123456
Status:             FILLED
Executed Quantity:  0.01
Average Price:      83210.5

SUCCESS
```

---

## Logs

All requests, responses, and errors are logged to `bot.log`:

```
2026-03-13 12:00:11 INFO Request: MARKET BUY BTCUSDT qty=0.01
2026-03-13 12:00:12 INFO Response: orderId=981234 status=FILLED
2026-03-13 12:02:10 INFO Request: LIMIT SELL BTCUSDT qty=0.01 price=75000
2026-03-13 12:02:11 INFO Response: orderId=981245 status=NEW
2026-03-13 12:05:30 INFO Request: STOP_LIMIT SELL BTCUSDT qty=0.01 price=74500 stopPrice=75000
2026-03-13 12:05:31 INFO Response: orderId=981260 status=NEW
```

---

## Assumptions

- All orders are placed on the **Binance Futures Testnet (USDT-M)** — no real funds are used.
- Stop-Limit orders use `timeInForce=GTC` (Good Till Cancelled).
- The `.env` file must be present with valid Futures Testnet credentials before running.
- Quantity precision follows Binance symbol rules (e.g. `0.001` BTC minimum for BTCUSDT on testnet).
