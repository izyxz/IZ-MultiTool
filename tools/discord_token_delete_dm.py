import requests
import threading
from colorama import init
from datetime import datetime
import os
import requests
import threading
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
[1] Discord Token Delete DM
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(0,0,0), end_color=(255,255,255))

def log_with_time(message):
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] {message}")

init(autoreset=True)

def extract_tokens(file_path):
    try:
        with open(file_path, 'r') as file:
            lines = file.readlines()
        
        tokens = [line.strip() for line in lines[2:] if line.strip()]
        return tokens
    except Exception as e:
        gradient_print(f"[!] Error reading tokens file: {e}", start_color=(139,0,0), end_color=(255,102,102))
        return []

def get_token_info(token):
    try:
        response = requests.get(
            'https://discord.com/api/v8/users/@me',
            headers={'Authorization': token, 'Content-Type': 'application/json'}
        )
        api = response.json()
        status = "Valid" if response.status_code == 200 else "Invalid"
        
        username_discord = api.get('username', "None") + '#' + api.get('discriminator', "None")
        return status, username_discord, token
    except:
        return "Invalid", "None", token

def display_tokens(tokens):
    token_info_list = []
    gradient_print(" Available Tokens:", start_color=(128,128,128), end_color=(255,255,255))
    
    for idx, token in enumerate(tokens, start=1):
        status, username, short_token = get_token_info(token)
        short_token = token[:40] + "..." if len(token) > 40 else token
        gradient_print(f"Status: {status} | User: {username} | Token: {short_token}", start_color=(128,128,128), end_color=(255,255,255))
        token_info_list.append((status, username, token))
    
    return token_info_list

def run():
    tokens_file_path = "tools/discord-tokens.txt"
    tokens = extract_tokens(tokens_file_path)
    
    if not tokens:
        gradient_print("[!] No tokens found in /tools/discord-tokens.txt  -  Exiting...", start_color=(139,0,0), end_color=(255,102,102))
        return
    
    token_info_list = display_tokens(tokens)
    
    gradient_print("[+] Enter token choice or 'A' to use all: ", start_color=(128,128,128), end_color=(255,255,255))

    choice = input().strip()

    
    if choice.lower() == 'a':
        selected_tokens = tokens 
    elif choice.isdigit() and 1 <= int(choice) <= len(tokens):
        selected_tokens = [tokens[int(choice) - 1]]  
    else:
        gradient_print("[!] No tokens found in /tools/discord-tokens.txt  -  Exiting...", start_color=(139,0,0), end_color=(255,102,102))
        return
    
    gradient_print("[!] WARNING: This will DELETE ALL DMs for the selected account(s)!", start_color=(128,128,128), end_color=(255,255,255))
    gradient_print("[?] Are you sure you want to proceed? (y/n): ", start_color=(128,128,128), end_color=(255,255,255))
    confirm = input().strip().lower()

    if confirm != 'y':
        print()
        gradient_print("[!] Action cancelled. Exiting...", start_color=(128,128,128), end_color=(255,255,255))
        return
    
    for token in selected_tokens:
        def dm_deleter(token, channels):
            for channel in channels:
                try:
                    requests.delete(
                        f'https://discord.com/api/v7/channels/{channel["id"]}',
                        headers={'Authorization': token}
                    )
                    gradient_print(f"[+] Status: Deleted | Channel ID: {channel['id']}", start_color=(128,128,128), end_color=(255,255,255)) 
                except Exception as e:
                    gradient_print(f"[!] Error Deleting Channel ID {channel['id']}: {e}", start_color=(139,0,0), end_color=(255,102,102))
                    return

        gradient_print("[+] Retrieving DM Channels...", start_color=(0,100,0), end_color=(144,238,144))
        channels_response = requests.get(
            "https://discord.com/api/v9/users/@me/channels",
            headers={'Authorization': token}
        )
        channels = channels_response.json()

        if not channels:
            gradient_print(f"[!] No DMs found for token: {token}.", start_color=(128,128,128), end_color=(255,255,255))
            continue

        gradient_print(f"[!] Deleting All DMs for token: {token}...", start_color=(128,128,128), end_color=(255,255,255))

        processes = []
        for channel_batch in [channels[i:i + 3] for i in range(0, len(channels), 3)]:
            t = threading.Thread(target=dm_deleter, args=(token, channel_batch))
            t.start()
            processes.append(t)

        for process in processes:
            process.join()

        gradient_print(f"[+] DM Deletion Completed for Token: {token}!", start_color=(0,100,0), end_color=(144,238,144))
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
                os.system('cls' if os.name == 'nt' else 'clear')
                gradient_print(menu, start_color=(128,128,128), end_color=(255,255,255))
                run()
            else:
                log_with_time("\033[31m[!] Invalid choice \033[0m")
        except ValueError:
            log_with_time("\033[31m[!] Please enter a valid number\033[0m")
        input("\nPress Enter to return to the main menu...\033[0m")

if __name__ == "__main__":
    main()