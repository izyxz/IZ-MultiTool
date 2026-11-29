import requests
import os
import requests
from rgbprint import gradient_print
from datetime import datetime

menu = r"""
           _____ __                     __  ___         ________ 
          / ___// /_  ____ _      __   /  |/  /_  __   /  _/ __ \
          \__ \/ __ \/ __ \ | /| / /  / /|_/ / / / /   / // /_/ /
         ___/ / / / / /_/ / |/ |/ /  / /  / / /_/ /  _/ // ____/ 
        /____/_/ /_/\____/|__/|__/  /_/  /_/\__, /  /___/_/      
                                           /____/                
"""
menu2 = """
[0] Back to main
[1] Show My IP
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(0,0,0), end_color=(255,255,255))

def log_with_time(message):
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] {message}")


def run():
    try:
        response = requests.get("https://api64.ipify.org?format=json")
        data = response.json()
        gradient_print(f"Your Public IP Address: [{data['ip']}]",
               start_color=(128,128,128), end_color=(255,255,255))
    except Exception as e:
        gradient_print(f"[!] Error Fetching Your IP Address... Please Check Your Connection: [{e}]",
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