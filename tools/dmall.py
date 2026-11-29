import os
import requests
import time
from rgbprint import gradient_print

menu = r"""
            ____                  ____
           / __ \____ ___  ____ _/ / /
          / / / / __ `__ \/ __ `/ / / 
         / /_/ / / / / / / /_/ / / /  
        /_____/_/ /_/ /_/\__,_/_/_/   
                              
"""
menu2 = """
[0] Back to main
[1] Dmall Friends (SelfBot)
[2] Dmall Dm Open (SelfBot)
[3] Dmall Server (Bot)
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(128,128,128), end_color=(255,255,255))

def dmall_friends(token_discord):
    gradient_print(f"Message ({user} pour mentionner): ", start_color=(128,128,128), end_color=(255,255,255))
    message = input().strip()
    header = {'Authorization': token_discord, 'Content-Type': 'application/json'}

    try:
        response = requests.get('https://discord.com/api/v9/users/@me/relationships', headers=header)
        if response.status_code != 200:
            gradient_print(f"[!] Error retrieving friends ({response.status_code})", start_color=(139,0,0), end_color=(255,102,102))

            return

        friends = response.json()
        for friend in friends:
            try:
                user_id = friend['user']['id']
                username = friend['user']['username']
                discriminator = friend['user']['discriminator']
                mention = f"<@{user_id}>"
                user_message = message.replace("{user}", mention)
                
                try:
                    channel_response = requests.post(
                        'https://discord.com/api/v9/users/@me/channels',
                        headers=header,
                        json={"recipient_id": user_id}
                    )
                    if channel_response.status_code != 200:
                        gradient_print(f"[!] Error creating channel for {username}#{discriminator} ({channel_response.status_code})", start_color=(139,0,0), end_color=(255,102,102))
                        continue

                    channel_id = channel_response.json()['id']
                    dm_response = requests.post(
                        f'https://discord.com/api/v9/channels/{channel_id}/messages',
                        headers=header,
                        json={"content": user_message}
                    )

                    if dm_response.status_code == 200:
                        gradient_print(f"[+] Message sent to {username}#{discriminator}", start_color=(128,128,128), end_color=(255,25,255))
                    else:
                        gradient_print(f"[!] Message not sent to {username}#{discriminator} ({dm_response.status_code})",start_color=(139,0,0), end_color=(255,102,102))

                    time.sleep(0.5)
                    
                except Exception as e:
                    gradient_print(f"[!] Error : {e}", start_color=(139,0,0), end_color=(255,102,102))

            except KeyError as e:
                gradient_print(f"[!] Missing key in the answer : {e}",
               start_color=(128,128,128), end_color=(255,255,255))

                gradient_print(f"Complete answer for this user : {friend}",
               start_color=(128,128,128), end_color=(255,255,255))


    except Exception as e:
        gradient_print(f"[!] Error retrieving friends : {e}", start_color=(139,0,0), end_color=(255,102,102))


def dmall_open(token_discord):
    message = input('\033[31mMessage ({user} to mention): \033[0m')
    header = {'Authorization': token_discord, 'Content-Type': 'application/json'}

    try:
        response = requests.get('https://discord.com/api/v9/users/@me/channels', headers=header)
        if response.status_code != 200:
            gradient_print(f"[!] Error retrieving open DMs ({response.status_code})", start_color=(139,0,0), end_color=(255,102,102))

            return

        open_dms = response.json()
        for dm in open_dms:
            try:
                user_id = dm['recipients'][0]['id']
                username = dm['recipients'][0]['username']
                discriminator = dm['recipients'][0]['discriminator']
                mention = f"<@{user_id}>"
                user_message = message.replace("{user}", mention)
                
                dm_response = requests.post(
                    f'https://discord.com/api/v9/channels/{dm["id"]}/messages',
                    headers=header,
                    json={"content": user_message}
                )

                if dm_response.status_code == 200:
                    gradient_print(f"[+] Message sent to {username}#{discriminator}", start_color=(0,128,0), end_color=(144,238,144))

                else:
                    gradient_print(f"[!] Message not sent to {username}#{discriminator} ({dm_response.status_code})", start_color=(139,0,0), end_color=(255,102,102))

                time.sleep(0.5)
            except Exception as e:
                gradient_print(f"[!] Error : {e}", start_color=(139,0,0), end_color=(255,102,102))


    except Exception as e:
        gradient_print(f"[!] Error retrieving open DMs : {e}", start_color=(139,0,0), end_color=(255,102,102))


def dmall_server(token_bot, server_id):
    gradient_print(f"Message ({username} to mention): ",start_color=(128,128,128), end_color=(255,255,255))
    message = input().strip()

    header = {'Authorization': f'Bot {token_bot}', 'Content-Type': 'application/json'}

    try:
        response = requests.get(f'https://discord.com/api/v9/guilds/{server_id}/members?limit=1000', headers=header)
        if response.status_code != 200:
            gradient_print(f"[!] Error retrieving members from server ({response.status_code})", start_color=(139,0,0), end_color=(255,102,102))

            return

        members = response.json()
        for member in members:
            try:
                user_id = member['user']['id']
                username = member['user']['username']
                discriminator = member['user']['discriminator']
                mention = f"<@{user_id}>"
                user_message = message.replace("{user}", mention)
                
                try:
                    channel_response = requests.post(
                        'https://discord.com/api/v9/users/@me/channels',
                        headers=header,
                        json={"recipient_id": user_id}
                    )
                    if channel_response.status_code != 200:
                        gradient_print(f"[!] Error creating channel for {username}#{discriminator} ({channel_response.status_code})", start_color=(139,0,0), end_color=(255,102,102))

                        continue

                    channel_id = channel_response.json()['id']
                    dm_response = requests.post(
                        f'https://discord.com/api/v9/channels/{channel_id}/messages',
                        headers=header,
                        json={"content": user_message}
                    )

                    if dm_response.status_code == 200:
                        gradient_print(f"[+] Message sent to {username}#{discriminator}", start_color=(0,128,0), end_color=(144,238,144))

                    else:
                        gradient_print(f"[!] Error sending message to {username}#{discriminator} ({dm_response.status_code})", start_color=(139,0,0), end_color=(255,102,102))


                    time.sleep(0.5)

                except Exception as e:
                    gradient_print(f"[!] Error : {e}", start_color=(139,0,0), end_color=(255,102,102))

            except KeyError as e:
                print(f"\033[31m[!] Missing key in the answer : {e}\033[0m")
                print(f"Complete answer for this user : {member}\033[0m")

    except Exception as e:
        gradient_print(f"[!] Error : {e}", start_color=(139,0,0), end_color=(255,102,102))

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
                gradient_print(menu, start_color=(0,0,0), end_color=(255,255,255))
                token_discord = input('\033[31mToken : \033[0m')
                dmall_friends(token_discord)
            elif choice == 2:
                os.system('cls' if os.name == 'nt' else 'clear')
                gradient_print(menu, start_color=(0,0,0), end_color=(255,255,255))
                token_discord = input('\033[31mToken : \033[0m')
                dmall_open(token_discord)
            elif choice == 3:
                os.system('cls' if os.name == 'nt' else 'clear')
                gradient_print(menu, start_color=(0,0,0), end_color=(255,255,255))
                token_bot = input('\033[31mToken : \033[0m')
                server_id = input('\033[31mGuild ID : \033[0m')
                dmall_server(token_bot, server_id)
            else:
                print("\033[31m[!] > Invalid choice < [!]\033[0m")
        except ValueError:
            print("\033[31m[!] Please enter a valid number\033[0m")
        input("\nPress Enter to return to the main menu...\033[0m")

if __name__ == "__main__":
    main()