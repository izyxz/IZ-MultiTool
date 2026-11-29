import os
import webbrowser
import time
from rgbprint import gradient_print

menu = r"""
            ____  _                          __   _____                          
           / __ \(_)_____________  _________/ /  / ___/___  ______   _____  _____
          / / / / / ___/ ___/ __ \/ ___/ __  /   \__ \/ _ \/ ___/ | / / _ \/ ___/
         / /_/ / (__  ) /__/ /_/ / /  / /_/ /   ___/ /  __/ /   | |/ /  __/ /    
        /_____/_/____/\___/\____/_/   \__,_/   /____/\___/_/    |___/\___/_/     
                                                                         
"""
menu2 = """
[0] Back to main
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(0,0,0), end_color=(255,255,255))

time.sleep(1)
webbrowser.open('https://discord.gg/7qEpDGWaf')

def main():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        show_menu()
        try:
            choice = int(input('Choise >> '))
            if choice == 0:
                os.system('python IZ_Tool.py')
                break
            else:
                print("\033[31m[!] >\033[0m Invalid choice \033[31m< [!]\033[0m")
        except ValueError:
            print("\033[31m[!] Please enter a valid number\033[0m")
        input("\nPress Enter to return to the main menu...\033[0m")

if __name__ == "__main__":
    main()
