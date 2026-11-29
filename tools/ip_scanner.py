import requests
from colorama import Fore, init
import os
from datetime import datetime
from rgbprint import gradient_print

menu = r"""
            ________     _____                                 
           /  _/ __ \   / ___/_________ _____  ____  ___  _____
           / // /_/ /   \__ \/ ___/ __ `/ __ \/ __ \/ _ \/ ___/
         _/ // ____/   ___/ / /__/ /_/ / / / / / / /  __/ /    
        /___/_/       /____/\___/\__,_/_/ /_/_/ /_/\___/_/     
                                                       
"""
menu2 = """
[0] Back to main
[1] IP Scanner
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(0,0,0), end_color=(255,255,255))

def log_with_time(message):
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] {message}")

init(autoreset=True)

def run():
    gradient_print("Enter Target IP Address: ",
               start_color=(128,128,128), end_color=(255,255,255))
    ip_address = input().strip()

    print()
    try:
        response = requests.get(f"https://ipinfo.io/{ip_address}/json")
        data = response.json()
        
        for key, value in data.items():
            gradient_print(f"[+] {key.capitalize():<12}: {value}",
                   start_color=(0,128,0), end_color=(144,238,144))
  
    except Exception as e:
        gradient_print(f"[!] Error Fetching IP Information: {e}",
               start_color=(128,128,128), end_color=(255,255,255))
        return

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
                run()
            else:
                log_with_time("\033[31m[!] Invalid choice \033[0m")
        except ValueError:
            log_with_time("\033[31m[!] Please enter a valid number\033[0m")
        input("\nPress Enter to return to the main menu...\033[0m")

if __name__ == "__main__":
    main()