import requests
import time
import os
import threading
from datetime import datetime
from rgbprint import gradient_print

menu = r"""
         _       __     __    __  __            __  
        | |     / /__  / /_  / / / /___  ____  / /__
        | | /| / / _ \/ __ \/ /_/ / __ \/ __ \/ //_/
        | |/ |/ /  __/ /_/ / __  / /_/ / /_/ / ,<   
        |__/|__/\___/_.___/_/ /_/\____/\____/_/|_|  
                                            
"""
menu2 = """
[0] Back to main
[1] Message Spam
[2] Webhook Delete
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(0,0,0), end_color=(255,255,255))

def log_with_time(message):
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] {message}")

def webhookspam():

    gradient_print("Enter the WebHook you want to spam", start_color=(128,128,128), end_color=(255,255,255))
    gradient_print("WebHook Link: ", start_color=(128,128,128), end_color=(255,255,255))
    webhook = input().strip()

    try:
        requests.post(webhook, json={'content': ""})
    except:
        gradient_print("Your WebHook is invalid !", start_color=(139,0,0), end_color=(255,102,102))
        time.sleep(2)
        return
    
    gradient_print("\nEnter the message to spam:",
               start_color=(128,128,128), end_color=(255,255,255))
    message = input("Message: ").strip()

    gradient_print("\nAmount of messages to send",
               start_color=(128,128,128), end_color=(255,255,255))

    gradient_print("Amount: ", start_color=(128,128,128), end_color=(255,255,255))
    amount = int(input().strip())

    def spam():
        requests.post(webhook, json={'content': message})
    for x in range(amount):
        threading.Thread(target = spam).start()

    gradient_print("[+] Webhook has been correctly spammed", start_color=(0,100,0), end_color=(144,238,144))

def webhooksremover():
    try:
        gradient_print("\nEnter the WebHook you want to delete",
                   start_color=(128,128,128), end_color=(255,255,255))
        webhook = input("WebHook Link: ").strip()
        requests.delete(webhook)

        gradient_print("\n[+] Webhook has been deleted!",
                   start_color=(0,100,0), end_color=(144,238,144))
    except:
        gradient_print("\n[-] Webhook could not be deleted\n",
                   start_color=(139,0,0), end_color=(255,102,102))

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
                webhookspam()
            elif choice == 2:
                webhooksremover()
            else:
                log_with_time("\033[31m[!] Invalid choice \033[0m")
        except ValueError:
            log_with_time("\033[31m[!] Please enter a valid number\033[0m")
        input("\nPress Enter to return to the main menu...\033[0m")

if __name__ == "__main__":
    main()