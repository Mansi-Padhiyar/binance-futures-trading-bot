# Binance Futures Trading Bot

A simple CLI-based Binance Futures Trading Bot built using Python.

## Features
- Place MARKET orders
- Place LIMIT orders
- Environment variable support
- Logging system
- Input validation

## Setup Instructions

1. Clone the repository
2. Create virtual environment:
   python -m venv venv

3. Activate environment:
   venv\Scripts\activate

4. Install dependencies:
   pip install -r requirements.txt

5. Create .env file and add:
   API_KEY=your_api_key
   API_SECRET=your_api_secret

6. Run:
   python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002