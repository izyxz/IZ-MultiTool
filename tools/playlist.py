import os
import webbrowser
import time

menu = """
             ██▓███   ██▓    ▄▄▄     ▓██   ██▓ ██▓     ██▓  ██████ ▄▄▄█████▓
            ▓██░  ██▒▓██▒   ▒████▄    ▒██  ██▒▓██▒    ▓██▒▒██    ▒ ▓  ██▒ ▓▒
            ▓██░ ██▓▒▒██░   ▒██  ▀█▄   ▒██ ██░▒██░    ▒██▒░ ▓██▄   ▒ ▓██░ ▒░
            ▒██▄█▓▒ ▒▒██░   ░██▄▄▄▄██  ░ ▐██▓░▒██░    ░██░  ▒   ██▒░ ▓██▓ ░ 
            ▒██▒ ░  ░░██████▒▓█   ▓██▒ ░ ██▒▓░░██████▒░██░▒██████▒▒  ▒██▒ ░ 
            ▒▓▒░ ░  ░░ ▒░▓  ░▒▒   ▓▒█░  ██▒▒▒ ░ ▒░▓  ░░▓  ▒ ▒▓▒ ▒ ░  ▒ ░░   
            ░▒ ░     ░ ░ ▒  ░ ▒   ▒▒ ░▓██ ░▒░ ░ ░ ▒  ░ ▒ ░░ ░▒  ░ ░    ░    
            ░░         ░ ░    ░   ▒   ▒ ▒ ░░    ░ ░    ▒ ░░  ░  ░    ░      
             ░  ░     ░  ░░ ░         ░  ░ ░        ░           
                          ░ ░                                   
"""
menu2 = """
[0] Back to main
"""

def show_menu():
    print(f"\033[31m{menu}")
    print(f"{menu2}")

time.sleep(1)
webbrowser.open('https://open.spotify.com/playlist/3UzUHqz8FfMhloxpQ3EU6k?si=bce7be7b3ffe4778')

def main():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        show_menu()
        try:
            choice = int(input('Choise >> '))
            if choice == 0:
                os.system('python Zydr3x-Tool.py')
                break
            else:
                print("\033[31m[!] >\033[0m Invalid choice \033[31m< [!]\033[0m")
        except ValueError:
            print("\033[31m[!] Please enter a valid number\033[0m")
        input("\nPress Enter to return to the main menu...\033[0m")

if __name__ == "__main__":
    main()
