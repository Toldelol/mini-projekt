from ui import clear_screen, get_user_input, show_prices  
from crypto import get_prices  
from utils import logging  

def main():  
    logging.info("Startar Krypto-CLI")  
    while True:  
        coins = get_user_input()  
        if coins is None:  
            clear_screen()  
            print("Hej då!")  
            break  
        prices = get_prices(coins)  
        show_prices(prices)  
    logging.info("Avslutar Krypto-CLI")  

if __name__ == "__main__":  
    main()  