import os
from datetime import datetime
from rgbprint import gradient_print

menu = r"""
           _____                          
          / ___/___  ______   _____  _____
          \__ \/ _ \/ ___/ | / / _ \/ ___/
         ___/ /  __/ /   | |/ /  __/ /    
        /____/\___/_/    |___/\___/_/     
                                  
"""
menu2 = """
[0] Back to main
[1] ServerLookup
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(0,0,0), end_color=(255,255,255))

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def log_with_time(message):
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] {message}")


def serverlookup():

    gradient_print("You can find:\n",
               start_color=(139,0,0), end_color=(255,99,71))

    gradient_print("          Invite Link           Inviter Username       Guild Banner           Guild Splash",
               start_color=(139,0,0), end_color=(255,99,71))
    gradient_print("          Channel Name          Inviter ID             Guild Description      Guild Features",
               start_color=(139,0,0), end_color=(255,99,71))
    gradient_print("          Channel ID            Guild Name             Custom Invite Link",
               start_color=(139,0,0), end_color=(255,99,71))
    gradient_print("          Expiration Date       Guild ID               Verification Level\n",
               start_color=(139,0,0), end_color=(255,99,71))

    gradient_print("Insert end part of Discord server link (example: https://discord.gg/M8nJN8sO = M8nJN8sO)\nInvite link: ",
               start_color=(128,128,128), end_color=(255,255,255))

    invitelink = input()

    main()

    if invitelink.status_code == 200:
        res_json = invitelink.json()


        gradient_print(f"""
Invitation Information:
          Invite Link: https://discord.gg/{res_json["code"]}
          Channel: {res_json["channel"]["name"]} ({res_json["channel"]["id"]})
          Expiration Date: {res_json["expires_at"]}

Inviter Information:
          Username: {res_json["inviter"]["username"]}#{res_json["inviter"]["discriminator"]}
          User ID: {res_json["inviter"]["id"]}

Server Information:
           Name:  {res_json["guild"]["name"]}
           Server ID:  {res_json["guild"]["id"]}
           Banner:  {res_json["guild"]["banner"]}
           Description:  {res_json["guild"]["description"]}
           Custom Invite Link:  {res_json["guild"]["vanity_url_code"]}
           Verification Level:  {res_json["guild"]["verification_level"]}
           Splash:  {res_json["guild"]["splash"]}
           Features:  {res_json["guild"]["features"]}
""", start_color=(128,128,128), end_color=(255,255,255))
    else:
        gradient_print("An error occurred while sending request", start_color=(128,128,128), end_color=(255,255,255))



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
                serverlookup()
            else:
                log_with_time("\033[31m[!] Invalid choice \033[0m")
        except ValueError:
            log_with_time("\033[31m[!] Please enter a valid number\033[0m")
        input("\nPress Enter to return to the main menu...\033[0m")

if __name__ == "__main__":
    main()
