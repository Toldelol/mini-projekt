from ui import clear_screen, get_user_input, show_prices  
from crypto import get_prices  
from utils.logger import CustomLogger; log = CustomLogger('myapp'); log.info('Starting...')

def main():  
    log.info("Startar Krypto-CLI")  
    while True:  
        coins = get_user_input()  
        if coins is None:  
            clear_screen()  
            print("Hej då!")  
            break  
        prices = get_prices(coins)  
        show_prices(prices)  
    log.info("Avslutar Krypto-CLI")  

if __name__ == "__main__":  
    main()  