import logging  

# Konfigurera en enkel logger  
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")  

def format_price(price):  
    return f"{price:,.2f}".replace(",", " ")  

def estimate_sek(usd_price):  
    return usd_price * 9.5  # Ungefärlig USD/SEK-kurs  