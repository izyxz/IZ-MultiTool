import os
import time
from pystyle import Anime, Colors, Colorate, Center, Write, System
import shutil
from discord.ext import commands
from rgbprint import gradient_print, gradient_scroll, Color
import ctypes

ctypes.windll.kernel32.SetConsoleTitleW("@IZ Tool Menu v1.2" \
"")

usuario = os.getlogin()

def get_terminal_size():
    return shutil.get_terminal_size()

def center_text(text, width):
    lines = text.splitlines()
    centered_lines = [line.center(width) for line in lines]
    return "\n".join(centered_lines)

def blinking():
    text = """\
                             __                    ___            
                            / /   ____  ____ _____/ (_)___  ____ _
                           / /   / __ \/ __ `/ __  / / __ \/ __ `/
                          / /___/ /_/ / /_/ / /_/ / / / / / /_/ / 
                         /_____/\____/\__,_/\__,_/_/_/ /_/\__, /  
                                                         /____/   

                           Expande la Ventana / Expand window
                                        ─────>>
    """

    terminal_size = get_terminal_size()
    centered_text = center_text(text, terminal_size.columns)
    Anime.Fade(Center.Center(text), Colors.black_to_white, Colorate.Vertical, time=3)

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    
    blinking()
    
    os.system('cls' if os.name == 'nt' else 'clear')
    
    menu = r"""
                                    ___  ________          _________  ________  ________  ___          
                                    |\  \|\_____  \        |\___   ___\\   __  \|\   __  \|\  \         
                                    \ \  \\|___/  /|       \|___ \  \_\ \  \|\  \ \  \|\  \ \  \        
                                     \ \  \   /  / /            \ \  \ \ \  \\\  \ \  \\\  \ \  \       
                                      \ \  \ /  /_/__            \ \  \ \ \  \\\  \ \  \\\  \ \  \____  
                                       \ \__\\________\           \ \__\ \ \_______\ \_______\ \_______\
                                        \|__|\|_______|            \|__|  \|_______|\|_______|\|_______|                                     
                                                                    
                                                             ╔───────────────────╗
                                                             │  [50] > Credits   │                    
                 ╔───────────────────────────────────────────╚─────────┰─────────╝────────────────────────────────────────────────╗
                 │                                                     │                                                          │
       ╔─────────╀─────────────────────────╗      ╔────────────────────╀─────────────────────╗      ╔─────────────────────────────╀───────╗
       ┣━━━━━━━━━╳━━━━━━━━━━━━━━━━━━━━━━━━━┫      ┣━━━━━━━━━━━━━━━━━━━━╳━━━━━━━━━━━━━━━━━━━━━┫      ┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╳━━━━━━━┫
       ├─ [1] > IP Info                    │      ├─  [9] > Discord Token Info               │      ├─ [17] > House CHanger               │
       ├─ [2] > Nitro Generator            │      ├─  [10] > Discord Token Nuker             │      ├─ [18] > Server Lookup               │
       ├─ [3] > Discord Raid               │      ├─  [11] > Discord Token Joiner            │      ├─ [19] > Account Disable             │
       ├─ [4] > Phone Number Lookup        │      ├─  [12] > Discord Token BruteForce        │      ├─ [20] > IP Scanner                  │
       ├─ [5] > Email Info                 ├──────╀─  [13] > Discord Token Generator         ┝──────╀─ [21] > Show My IP                  │
       ├─ [6] > Username Tracker           │      ├─  [14] > Discord Token Delete DM         │      ├─ [22] > Password Generator          │
       ├─ [7] > SQL Vulnerability          │      ├─  [15] > Discord Token Info V2           │      ├─ [23] > Proxy Scraper               │
       ├─ [8] > Dmall                      │      ├─  [16] > Weebhook                        │      ├─ [24] > Grabber                     │
       ┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫      ┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫      ┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
       ╚───────────────────────────────────╝      ╚──────────────────────────────────────────╝      ╚─────────────────────────────────────╝
   """
    while True:
        gradient_print(menu, start_color=(128,128,128), end_color=(255,255,255))
        prompt_text = """      ┌───( User@IZTool )─/Main ]\n      └─ $ """
        gradient_print(prompt_text, start_color=(128,128,128), end_color=(255,255,255), end="")
        
        try:
            choice = int(input())
            def choice_script(choice):
                if choice == 0:
                    os.system('python ./tools/discord.py')
                elif choice == 1:
                    os.system('python ./tools/geoip.py')
                elif choice == 2:
                    os.system('python ./tools/discord_nitro_generator.py')
                elif choice == 3:
                    os.system('python ./tools/discord_raid.py')
                elif choice == 4:
                    os.system('python ./phone_number.py')
                elif choice == 5:
                    os.system('python ./tools/mail_info.py')
                elif choice == 6:
                    os.system('python ./tools/username_tracker.py')
                elif choice == 7:
                    os.system('python ./tools/sql_vulnerability.py')
                elif choice == 8:
                    os.system('python ./tools/dmall.py')
                elif choice == 9:
                    os.system('python ./tools/discord_token_info.py')
                elif choice == 10:
                    os.system('python ./tools/discord_token_nuker.py')
                elif choice == 11:
                    os.system('python ./tools/login.py')
                elif choice == 12:
                    os.system('python ./tools/discord_token_bruteforce.py')
                elif choice == 13:
                    os.system('python ./tools/token_generator.py')
                elif choice == 14:
                    os.system('python ./tools/discord_token_delete_dm.py')
                elif choice == 15:
                    os.system('python ./tools/tokeninfoV2')
                elif choice == 16:
                    os.system('python ./tools/webhook.py')
                elif choice == 17:
                    os.system('python ./tools/housechanger.py')
                elif choice == 18:
                    os.system('python ./tools/serverlookup.py')
                elif choice == 19:
                    os.system('python ./tools/disable.py')
                elif choice == 20:
                    os.system('python ./tools/ip_scanner.py')
                elif choice == 21:
                    os.system('python ./tools/show_my_ip.py')
                elif choice == 22:
                    os.system('python ./tools/password_generator.py')
                elif choice == 23:
                    os.system('python ./tools/proxyscraper.py')
                elif choice == 24:
                    os.system('python ./tools/grabber.py')
                elif choice == 50:
                    os.system('python ./tools/credits.py')
                else:
                    raise ValueError
            choice_script(choice)
            break
        except ValueError:
            print("\033[31m[!] >\033[0m Invalid Choice \033[31m< [!]\033[0m")
            time.sleep(2)
            os.system('cls' if os.name == 'nt' else 'clear')

if __name__ == "__main__":
    main()
