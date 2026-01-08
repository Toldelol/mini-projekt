import requests  
from utils import logging, estimate_sek  

def get_prices(coins):  
    coin_ids = ",".join(coins)  
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_ids}&vs_currencies=usd"  
    try:  
        response = requests.get(url, timeout=10)  
        response.raise_for_status()  
        data = response.json()  
        results = {}  
        for coin in coins:  
            if coin in data:  
                usd = data[coin]["usd"]  
                results[coin] = {"usd": usd, "sek": estimate_sek(usd)}  
            else:  
                logging.warning(f"Okänd coin: {coin}")  
        return results  
    except Exception as e:  
        logging.error(f"API-fel: {e}")  
        return None  