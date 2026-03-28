# 🤖 Binance Futures Testnet Trading Bot

A clean, CLI-based Python trading bot for placing orders on **Binance Futures Testnet (USDT-M)**.

---

## 📁 Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API client (REST wrapper)
│   ├── orders.py          # Order placement logic + output formatting
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Structured logging setup
├── cli.py                 # CLI entry point (argparse)
├── .env.example           # Environment variable template
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup

### 1. Register on Binance Futures Testnet
- Go to: https://testnet.binancefuture.com
- Create an account and generate API credentials

### 2. Clone / download this project

```bash
cd trading_bot
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure credentials

```bash
cp .env.example .env
# Edit .env and add your API key and secret
```

---

## 🚀 How to Run

### MARKET Order

```bash
# Market BUY
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# Market SELL
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
# Limit BUY at $85,000
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 85000

# Limit SELL at $95,000
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000
```

### STOP_MARKET Order (Bonus)

```bash
# Stop-Market BUY triggered at $86,000
python cli.py --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.001 --price 86000
```

---

## 📊 Sample Output

```
==================================================
         ORDER REQUEST SUMMARY
==================================================
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.001
==================================================

==================================================
         ORDER RESPONSE
==================================================
  Order ID   : 3924920123
  Symbol     : BTCUSDT
  Status     : FILLED
  Side       : BUY
  Type       : MARKET
  Qty        : 0.001
  Executed   : 0.001
  Avg Price  : 87423.50
==================================================
  ✅ Order placed SUCCESSFULLY!
==================================================
```

---

## 📋 Logs

Logs are saved to `logs/trading_bot_YYYYMMDD.log`.

Each log file captures:
- API request parameters (sanitized — no secrets)
- Full API responses
- Validation errors
- Network/API errors

---

## 🧠 Assumptions

- Only **USDT-M Futures** testnet is supported
- Quantity precision depends on the symbol (Binance may reject if too many decimals)
- For `LIMIT` orders, default `timeInForce` is `GTC` (Good Till Cancelled)
- `STOP_MARKET` uses `stopPrice` as the trigger price

---

## ✅ Features

| Feature | Status |
|--------|--------|
| MARKET orders | ✅ |
| LIMIT orders | ✅ |
| STOP_MARKET orders (Bonus) | ✅ |
| BUY & SELL support | ✅ |
| CLI with argparse | ✅ |
| Input validation | ✅ |
| Structured logging to file | ✅ |
| Error & exception handling | ✅ |
| Separate client/CLI layers | ✅ |
| `.env` based credentials | ✅ |
