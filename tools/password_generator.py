import random
import string
import os
from rgbprint import gradient_print
import random
import string
from datetime import datetime

menu = r"""
            ____                                          __
           / __ \____ ____________      ______  _________/ /
          / /_/ / __ `/ ___/ ___/ | /| / / __ \/ ___/ __  / 
         / ____/ /_/ (__  |__  )| |/ |/ / /_/ / /  / /_/ /  
        /_/    \__,_/____/____/ |__/|__/\____/_/   \__,_/   
                                                    
"""
menu2 = """
[0] Back to main
[1] Password Generator
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(0,0,0), end_color=(255,255,255))

def log_with_time(message):
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] {message}")

def generate_password():

    while True:
        try:
            gradient_print("Enter Desired Password Length (Minimum = 4, Maximum = 10,000): ",
               start_color=(128,128,128), end_color=(255,255,255))
            length = int(input().strip())

            if length < 4:
                gradient_print("[!] Password Must Be At Least 4 Characters. Please Try Again.",
                           start_color=(128,128,128), end_color=(255,255,255))
            elif length > 10000:
                gradient_print("[!] Password Length Cannot Exceed 10,000 Characters. Please Try Again.",
                           start_color=(128,128,128), end_color=(255,255,255))
            else:
                break
        except ValueError:
            gradient_print("[!] Invalid Input. Please Enter a Number",
                       start_color=(128,128,128), end_color=(255,255,255))

    gradient_print("Include Uppercase Letters? (y/n): ",
               start_color=(128,128,128), end_color=(255,255,255))
    include_uppercase = input().strip().lower() == 'y'


    gradient_print("Include Numbers? (y/n): ",
               start_color=(128,128,128), end_color=(255,255,255))
    include_numbers = input().strip().lower() == 'y'


    gradient_print("Include Special Characters? (y/n): ",
               start_color=(128,128,128), end_color=(255,255,255))
    include_specials = input().strip().lower() == 'y'


    if include_specials:
        gradient_print("Enter Special Characters to Include (Leave Empty for All): ",
                   start_color=(128,128,128), end_color=(255,255,255))
        specials_input = input().strip()

        specials_pool = specials_input if specials_input else string.punctuation
    else:
        specials_pool = ''

    print()

    if not (include_uppercase or include_numbers or include_specials):
        gradient_print("[!] You Must Select at Least One Character Set (Uppercase, Numbers, or Special Characters).",
               start_color=(128,128,128), end_color=(255,255,255))

    lowercase_pool = string.ascii_lowercase
    uppercase_pool = string.ascii_uppercase if include_uppercase else ''
    numbers_pool = string.digits if include_numbers else ''

    character_pool = lowercase_pool + uppercase_pool + numbers_pool + specials_pool

    password = []
    if include_uppercase:
        password.append(random.choice(uppercase_pool))
    if include_numbers:
        password.append(random.choice(numbers_pool))
    if include_specials:
        password.append(random.choice(specials_pool))
    password.append(random.choice(lowercase_pool))  

    remaining_length = length - len(password)
    if remaining_length > 0:
        password += random.choices(character_pool, k=remaining_length)

    random.shuffle(password)

    
    final_password = ''.join(password)
    gradient_print(f"\n[+] Generated Password: {final_password}\n",
               start_color=(0,128,0), end_color=(144,238,144))
    return final_password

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
                generate_password()
            else:
                log_with_time("\033[31m[!] Invalid choice \033[0m")
        except ValueError:
            log_with_time("\033[31m[!] Please enter a valid number\033[0m")
        input("\nPress Enter to return to the main menu...\033[0m")

if __name__ == "__main__":
    main()
