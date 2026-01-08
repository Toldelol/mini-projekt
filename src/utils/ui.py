import os  
from utils.logging import CustomLogger; log = CustomLogger('myapp'); log.info('Starting...')

def clear_screen():  
    os.system('cls' if os.name == 'nt' else 'clear')  

def get_user_input():  
    while True:  
        clear_screen()  
        print("=== Krypto-CLI ===")  
        print("Skriv coins separerade med komma (t.ex. bitcoin,ethereum) eller 'quit':")  
        user_input = input("> ").strip().lower()  
        if user_input == 'quit':  
            return None  
        if user_input:  
            return user_input.split(',')  
        print("Ogiltig input – försök igen.")  
        log.info("Ogiltig input från användare")  

def show_prices(prices):  
    clear_screen()  
    if not prices:  
        print("Inga priser hämtades.")  
        return  
    for coin, vals in prices.items():  
        print(f"{coin.capitalize()}:")  
        print(f"  USD: ${vals['usd']:,.2f}")  
        print(f"  SEK: ≈ {vals['sek']:,.0f} kr")  
    input("\nTryck enter för att fortsätta...")  