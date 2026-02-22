from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

class BinanceFuturesClient:
    def __init__(self):
        self.client = Client(
            api_key=os.getenv("API_KEY"),
            api_secret=os.getenv("API_SECRET"),
            testnet=True   # ✅ IMPORTANT
        )

    def place_order(self, **kwargs):
        return self.client.futures_create_order(**kwargs)