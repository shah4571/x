# Currency conversion utils
# Example: USD to TRX, USDT etc.

def usd_to_trx(usd_amount, trx_rate=1):
    """
    Convert USD to TRX
    trx_rate: 1 USD = trx_rate TRX
    """
    return round(usd_amount * trx_rate, 2)

def usd_to_usdt(usd_amount, usdt_rate=1):
    """
    Convert USD to USDT (BEP20)
    """
    return round(usd_amount * usdt_rate, 2)

def usd_to_bkash(usd_amount, bkash_rate=1):
    """
    Convert USD to Bkash
    """
    return round(usd_amount * bkash_rate, 2)
