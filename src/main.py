from utils.ui import clear_screen, get_user_input, show_prices  
from core.crypto import get_prices  
from utils.logging import CustomLogger; log = CustomLogger('myapp'); log.info('Starting...')
from core.config import get_config

def main():  
    config = get_config()
    logger = CustomLogger()
    logger.info("Programm starting")  

    action = get_user_input("Enter command, encrypt/decrypt")
    text = get_user_input("Enter text: ")
    key = get_user_input("Enter key: ")

    if action == "encrypt":
        result = encrypt_text(text, key)
    elif action == "decrypt":
        result = decrypt_text(text, key)
    else
        result = "Invalid action"

    print(result)

if __name__ == "__main__":  
    main()  