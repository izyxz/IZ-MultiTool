import phonenumbers
from phonenumbers import geocoder, carrier, timezone
import time
import os
from rgbprint import gradient_print

menu = r"""
            _   __                __             
           / | / /_  ______ ___  / /_  ___  _____
          /  |/ / / / / __ `__ \/ __ \/ _ \/ ___/
         / /|  / /_/ / / / / / / /_/ /  __/ /    
        /_/ |_/\__,_/_/ /_/ /_/_.___/\___/_/     
                                         
"""
menu2 = """
[0] Back to main
[1] Phone Number Tracker
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(0,0,0), end_color=(255,255,255))

def track_phone_number(phone_number):
    phone_number = ''.join(filter(str.isdigit, phone_number))
    try:
        parsed_number = phonenumbers.parse(f"+{phone_number}", None)
        if not phonenumbers.is_valid_number(parsed_number):
            gradient_print("[!] Invalid phone number format [!]",
               start_color=(128,128,128), end_color=(255,255,255))
            return
        
        number_info = {
            "Country": geocoder.description_for_number(parsed_number, 'en'),
            "ISP": carrier.name_for_number(parsed_number, 'en'),
            "Time Zone": ", ".join(timezone.time_zones_for_number(parsed_number)),
            "National Number": phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.NATIONAL),
            "International Number": phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.INTERNATIONAL),
            "E.164 Format": phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.E164),
            "Number Type": phonenumbers.number_type(parsed_number),
            "Possible Number": phonenumbers.is_possible_number(parsed_number)
        }
        
        print(f"\033[31mSearching for the number '+{phone_number}'..\n\033[0m")
        time.sleep(2)
        for key, value in number_info.items():
            gradient_print(f"{key}: {value}",
               start_color=(128,128,128), end_color=(255,255,255))
    
    except phonenumbers.NumberParseException:
        gradient_print("[!] Failed to parse phone number [!]",
               start_color=(128,128,128), end_color=(255,255,255))

def main():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        show_menu()
        try:
            gradient_print("┌───( User@IZTool )─/Main ]", start_color=(128, 128, 128), end_color=(255, 255, 255),)
            choice = int(input("└─ $"))
            if choice == 0:
                os.system('python IZ_Tool.py')
                break
            elif choice == 1:
                gradient_print("Phone Number >> ",
                   start_color=(128,128,128), end_color=(255,255,255))
                phone_number = input().strip()

                os.system('cls' if os.name == 'nt' else 'clear')
                gradient_print(menu, start_color=(0,0,0), end_color=(255,255,255))
                track_phone_number(phone_number)
            else:
                print("\033[31m[!]\033[0m Invalid choice \033[31m[!]\033[0m")
        except ValueError:
            print("\033[31mPlease enter a valid number\033[0m")
        input("\nPress Enter to return to the menu...\033[0m")

if __name__ == "__main__":
    main()
