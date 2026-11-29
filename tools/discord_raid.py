import os
from rgbprint import gradient_print

menu = """
            ____        _     __
           / __ \____ _(_)___/ /
          / /_/ / __ `/ / __  / 
         / _, _/ /_/ / / /_/ /  
        /_/ |_|\__,_/_/\__,_/   
                        
"""
menu2 = """
[0] Back to main
[1] Bot Raid
[2] SelfBot Raid
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(0,0,0), end_color=(255,255,255))
    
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
                os.system('python ./tools/bot_raid.py')
            elif choice == 2:
                os.system('python ./tools/self_raid.py')                
            else:
                print("\033[31m[!]\033[0m Invalid choice \033[31m[!]\033[0m")
        except ValueError:
            print("\033[31mPlease enter a valid number\033[0m")
        input("\nPress Enter to return to the menu...\033[0m")

if __name__ == "__main__":
    main()
