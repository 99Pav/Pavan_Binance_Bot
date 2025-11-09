import logging
from client_adapter import get_client_from_env
logger=logging.getLogger(__name__)

def place_limit_order(symbol, side, quantity, price, dry_run=False):
    if not symbol.endswith("USDT"): raise ValueError("Symbol must end with USDT")
    if quantity<=0: raise ValueError("Quantity must be positive")
    if price<=0: raise ValueError("Price must be positive")
    client=get_client_from_env()
    payload={'symbol':symbol,'side':side,'type':'LIMIT','quantity':quantity,'price':price,'timeInForce':'GTC'}
    if dry_run:
        logger.info('DRY-RUN: %s',payload)
        return {'status':'DRY-RUN','payload':payload}
    return client.futures_create_order(**payload)
