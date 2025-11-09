import os, logging
try:
    from binance.client import Client as BinanceClient
    BINANCE_AVAILABLE=True
except Exception:
    BINANCE_AVAILABLE=False

class MockClient:
    def __init__(self):
        self.logger=logging.getLogger("MockClient")
    def futures_create_order(self, **kwargs):
        self.logger.info("Mock futures_create_order called with %s", kwargs)
        return {"orderId":123456,"status":"NEW","symbol":kwargs.get("symbol"),"side":kwargs.get("side"),"type":kwargs.get("type")}

def get_client_from_env():
    api_key=os.environ.get("BINANCE_API_KEY")
    api_secret=os.environ.get("BINANCE_API_SECRET")
    if BINANCE_AVAILABLE and api_key and api_secret:
        return BinanceClient(api_key, api_secret, testnet=True)
    logging.getLogger().info("Using MockClient (dry-run).")
    return MockClient()
