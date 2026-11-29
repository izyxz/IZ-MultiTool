import requests
import time
from selenium import webdriver
import os
import requests
from datetime import datetime
from rgbprint import gradient_print

menu = r"""
          ______      __            
         /_  __/___  / /_____  ____ 
          / / / __ \/ //_/ _ \/ __ \
         / / / /_/ / ,< /  __/ / / /
        /_/  \____/_/|_|\___/_/ /_/ 
                            
"""
menu2 = """
[0] Back to main
[1] Token Login
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(0,0,0), end_color=(255,255,255))

def log_with_time(message):
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] {message}")

def autologin() :

    gradient_print("Enter the token of the account you want to connect to",
               start_color=(128,128,128), end_color=(255,255,255))

    gradient_print("Token: ",
               start_color=(128,128,128), end_color=(255,255,255))
    entertoken = input().strip()

    validityTest = requests.get('https://discordapp.com/api/v6/users/@me', headers={'Authorization': entertoken, 'Content-Type': 'application/json'})
    if validityTest.status_code != 200:
        gradient_print("\n[-] Invalid token",
               start_color=(128,128,128), end_color=(255,255,255))
        return
    try:
        driver = webdriver.Chrome(executable_path=r'util/chromedriver.exe')
        driver.maximize_window()
        driver.get('https://discord.com/login')
        js = 'function login(token) {setInterval(() => {document.body.appendChild(document.createElement `iframe`).contentWindow.localStorage.token = `"${token}"`}, 50);setTimeout(() => {location.reload();}, 500);}'
        time.sleep(3)
        driver.execute_script(js + f'login("{entertoken}")')
        time.sleep(10)
        if driver.current_url == 'https://discord.com/login':
            
            gradient_print("\n[-] Connection Failed",
               start_color=(128,128,128), end_color=(255,255,255))
            driver.close()
            return
        else:
            gradient_print("\n[+] Connection Established",
               start_color=(0,128,0), end_color=(144,238,144))
            return
    except:
        gradient_print("A problem occurred",
               start_color=(128,128,128), end_color=(255,255,255))
        time.sleep(2)
        return

def main():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        show_menu()
        try:
            gradient_print("┌───( User@IZTool )─/Main ]", start_color=(128, 128, 128), end_color=(255, 255, 255),)
            choice = int(input("└─ $"))
            if choice == 0:
                os.system('IZ_Tool.py')
                break
            elif choice == 1:
                autologin()
            else:
                log_with_time("\033[31m[!] Invalid choice \033[0m")
        except ValueError:
            log_with_time("\033[31m[!] Please enter a valid number\033[0m")
        input("\nPress Enter to return to the main menu...\033[0m")

if __name__ == "__main__":
    main()
