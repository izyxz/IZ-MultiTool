import requests
from colorama import Fore
import os
import requests
from datetime import datetime
from rgbprint import gradient_print, gradient_scroll, Color

menu = r"""
            __  __                         ________                               
           / / / /___  __  __________     / ____/ /_  ____ _____  ____ ____  _____
          / /_/ / __ \/ / / / ___/ _ \   / /   / __ \/ __ `/ __ \/ __ `/ _ \/ ___/
         / __  / /_/ / /_/ (__  )  __/  / /___/ / / / /_/ / / / / /_/ /  __/ /    
        /_/ /_/\____/\__,_/____/\___/   \____/_/ /_/\__,_/_/ /_/\__, /\___/_/     
                                                               /____/             
"""
menu2 = """
[0] Back to main
[1] HouseChanger
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(0,0,0), end_color=(255,255,255))

def log_with_time(message):
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] {message}")


def hypesquadchanger():

    gradient_print(
    f"Which house do you want to be part of:\n\n\n"
    f"          [01] Bravery\n\n"
    f"          [02] Brilliance\n\n"
    f"          [03] Balance\n\n",
    start_color=(128,128,128), end_color=(255,255,255)
    )

    gradient_print("Enter your House choice",
               start_color=(128,128,128), end_color=(255,255,255))
    house = input("Choice: ").lstrip("0")

    gradient_print("\nEnter the token of the account you want to change HypeSquad House",
               start_color=(128,128,128), end_color=(255,255,255))
    token = str(input("Token: "))

    validityTest = requests.get('https://discordapp.com/api/v6/users/@me', headers={'Authorization': token, 'Content-Type': 'application/json'})
    if validityTest.status_code != 200:
        gradient_print("\n[-] Invalid token",
               start_color=(128,128,128), end_color=(255,255,255))

        return
    else:
        headers = {'Authorization': token, 'Content-Type': 'application/json', 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) discord/0.0.305 Chrome/69.0.3497.128 Electron/4.0.8 Safari/537.36'}
        if house == "1": payload = {'house_id': 1}
        elif house == "2": payload = {'house_id': 2}
        elif house == "3": payload = {'house_id': 3}
        else:
            gradient_print("[-]          Invalid Choice",
               start_color=(128,128,128), end_color=(255,255,255))
            return
        r = requests.post('https://discordapp.com/api/v6/hypesquad/online', headers=headers, json=payload, timeout=10)
        if r.status_code == 204:
          gradient_print("\n[+] Hypesquad House changed",
               start_color=(0,128,0), end_color=(144,238,144))

          return
        else:
            gradient_print("\n[!] An error occurred, please retry",
               start_color=(139,0,0), end_color=(255,102,102))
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
                hypesquadchanger()
            else:
                log_with_time("\033[31m[!] Invalid choice \033[0m")
        except ValueError:
            log_with_time("\033[31m[!] Please enter a valid number\033[0m")
        input("\nPress Enter to return to the main menu...\033[0m")

if __name__ == "__main__":
    main()