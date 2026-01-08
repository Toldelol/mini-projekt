from utils.logging import CustomLogger; log = CustomLogger('myapp'); log.info('Starting...')  

def format_price(price):  
    return f"{price:,.2f}".replace(",", " ")  

def estimate_sek(usd_price):  
    return usd_price * 9.5  # Ungefärlig USD/SEK-kurs  