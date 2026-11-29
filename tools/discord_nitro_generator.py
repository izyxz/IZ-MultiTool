import os
import requests
import threading
import time
import random
import string
from datetime import datetime
from rgbprint import gradient_print

menu = r"""
            _   ___ __                ______                           __            
           / | / (_) /__________     / ____/__  ____  ___  _________ _/ /_____  _____
          /  |/ / / __/ ___/ __ \   / / __/ _ \/ __ \/ _ \/ ___/ __ `/ __/ __ \/ ___/
         / /|  / / /_/ /  / /_/ /  / /_/ /  __/ / / /  __/ /  / /_/ / /_/ /_/ / /    
        /_/ |_/_/\__/_/   \____/   \____/\___/_/ /_/\___/_/   \__,_/\__/\____/_/     
                                                                             
"""
menu2 = """
[0] Back to main
[1] Nitro Generator
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(0,0,0), end_color=(255,255,255))

def log_with_time(message):
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] {message}")

def check_nitro(nitro_code):
    response = requests.get(f"https://discord.com/api/v9/entitlements/gift-codes/{nitro_code}")
    return response.status_code, response.url

def send_webhook(webhook_url, message):
    requests.post(webhook_url, json={"content": message})

def generate_nitro_codes():
    while True:
        code = ''.join(random.choices(string.ascii_letters + string.digits, k=16))
        yield code

def nitro_generator():
    gradient_print(" Use Webhook? (y/n) >> ", start_color=(128,128,128), end_color=(255,255,255))
    use_webhook = input().strip().lower() == 'y'

    webhook_url = ''
    if use_webhook:
        gradient_print(" Webhook URL >> ", start_color=(128,128,128), end_color=(255,255,255))
        webhook_url = input().strip()

    gradient_print(" Number of Threads >> ", start_color=(128,128,128), end_color=(255,255,255))
    num_threads = int(input())


    found = threading.Event()

    def check_codes():
        for code in generate_nitro_codes():
            if found.is_set():
                break
            status_code, url = check_nitro(code)
            full_url = f"https://discord.gift/{code}"
            if status_code == 200:
                gradient_print(f"[+] Valid Nitro Code: {full_url}", start_color=(144,238,144), end_color=(0,100,0))

            if use_webhook:
                send_webhook(webhook_url, f"Valid Nitro Code: {full_url}")
            found.set()

            gradient_print(f"[-] Invalid Nitro Code: {full_url}", start_color=(255,102,102), end_color=(139,0,0))

    threads = [threading.Thread(target=check_codes) for _ in range(num_threads)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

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
                nitro_generator()
            else:
                log_with_time("\033[31m[!] Invalid choice \033[0m")
        except ValueError:
            log_with_time("\033[31m[!] Please enter a valid number\033[0m")
        input("\nPress Enter to return to the main menu...\033[0m")

if __name__ == "__main__":
    main()