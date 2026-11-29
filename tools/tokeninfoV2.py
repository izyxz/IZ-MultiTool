import os
import time
import requests
from colorama import Fore
from itertools import cycle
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
[1] Token Info
"""

def show_menu():
    gradient_print(menu, menu2, start_color=(0,0,0), end_color=(255,255,255))

def log_with_time(message):
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] {message}")

def tokeninfo():
    gradient_print(" You can find:\n\n", start_color=(128,128,128), end_color=(255,255,255))
    gradient_print("           Username            User ID                    Creation Date              Avatar URL\n", start_color=(128,128,128), end_color=(255,255,255))
    gradient_print("           Token               Nitro Status               Expiration date            Phone Number\n", start_color=(128,128,128), end_color=(255,255,255))
    gradient_print("           Email               2FA/MFA Enabled            Flags                      Language\n", start_color=(128,128,128), end_color=(255,255,255))
    gradient_print("           Email Verified      Payment Method             Payment Type\n\n\n\n""", start_color=(128,128,128), end_color=(255,255,255))
    global token
    gradient_print("Enter the token on which you want to find information", start_color=(128,128,128), end_color=(255,255,255))
    gradient_print("Token: ", start_color=(128,128,128), end_color=(255,255,255))
    token = input().strip()

    headers = {
        'Authorization': token,
        'Content-Type': 'application/json'
    }

    languages = {
    'da'    : 'Danish, Denmark',
    'de'    : 'German, Germany',
    'en-GB' : 'English, United Kingdom',
    'en-US' : 'English, United States',
    'es-ES' : 'Spanish, Spain',
    'fr'    : 'French, France',
    'hr'    : 'Croatian, Croatia',
    'lt'    : 'Lithuanian, Lithuania',
    'hu'    : 'Hungarian, Hungary',
    'nl'    : 'Dutch, Netherlands',
    'no'    : 'Norwegian, Norway',
    'pl'    : 'Polish, Poland',
    'pt-BR' : 'Portuguese, Brazilian, Brazil',
    'ro'    : 'Romanian, Romania',
    'fi'    : 'Finnish, Finland',
    'sv-SE' : 'Swedish, Sweden',
    'vi'    : 'Vietnamese, Vietnam',
    'tr'    : 'Turkish, Turkey',
    'cs'    : 'Czech, Czechia, Czech Republic',
    'el'    : 'Greek, Greece',
    'bg'    : 'Bulgarian, Bulgaria',
    'ru'    : 'Russian, Russia',
    'uk'    : 'Ukranian, Ukraine',
    'th'    : 'Thai, Thailand',
    'zh-CN' : 'Chinese, China',
    'ja'    : 'Japanese',
    'zh-TW' : 'Chinese, Taiwan',
    'ko'    : 'Korean, Korea'
    }

    cc_digits = {
        'american express': '3',
        'visa': '4',
        'mastercard': '5'
    }

    try:
        res = requests.get('https://discordapp.com/api/v6/users/@me', headers=headers)
    except:
        gradient_print("An error occurred while sending request",
               start_color=(128,128,128), end_color=(255,255,255))
        input()
        main()

    if res.status_code == 200:
        res_json = res.json()
        user_name = f'{res_json["username"]}#{res_json["discriminator"]}'
        user_id = res_json['id']
        avatar_id = res_json['avatar']
        avatar_url = f'https://cdn.discordapp.com/avatars/{user_id}/{avatar_id}.gif'
        phone_number = res_json['phone']
        email = res_json['email']
        mfa_enabled = res_json['mfa_enabled']
        flags = res_json['flags']
        locale = res_json['locale']
        verified = res_json['verified']
        
        language = languages.get(locale)
        from datetime import datetime
        creation_date = datetime.utcfromtimestamp(((int(user_id) >> 22) + 1420070400000) / 1000).strftime('%d-%m-%Y %H:%M:%S UTC')
        has_nitro = False
        res = requests.get('https://discordapp.com/api/v6/users/@me/billing/subscriptions', headers=headers)
        nitro_data = res.json()
        has_nitro = bool(len(nitro_data) > 0)

        if has_nitro:
            d1 = datetime.strptime(nitro_data[0]["current_period_end"].split('.')[0], "%Y-%m-%dT%H:%M:%S")
            d2 = datetime.strptime(nitro_data[0]["current_period_start"].split('.')[0], "%Y-%m-%dT%H:%M:%S")
            days_left = abs((d2 - d1).days)
        billing_info = []

        for x in requests.get('https://discordapp.com/api/v6/users/@me/billing/payment-sources', headers=headers).json():
            yy = x['billing_address']
            name = yy['name']
            address_1 = yy['line_1']
            address_2 = yy['line_2']
            city = yy['city']
            postal_code = yy['postal_code']
            state = yy['state']
            country = yy['country']

            if x['type'] == 1:
                cc_brand = x['brand']
                cc_first = cc_digits.get(cc_brand)
                cc_last = x['last_4']
                cc_month = str(x['expires_month'])
                cc_year = str(x['expires_year'])
                
                data = {
                    'Payment Type': 'Credit Card',
                    'Valid': not x['invalid'],
                    'CC Holder Name': name,
                    'CC Brand': cc_brand.title(),
                    'CC Number': ''.join(z if (i + 1) % 2 else z + ' ' for i, z in enumerate((cc_first if cc_first else '*') + ('*' * 11) + cc_last)),
                    'CC Exp. Date': ('0' + cc_month if len(cc_month) < 2 else cc_month) + '/' + cc_year[2:4],
                    'Address 1': address_1,
                    'Address 2': address_2 if address_2 else '',
                    'City': city,
                    'Postal Code': postal_code,
                    'State': state if state else '',
                    'Country': country,
                    'Default Payment Method': x['default']
                }

            elif x['type'] == 2:
                data = {
                    'Payment Type': 'PayPal',
                    'Valid': not x['invalid'],
                    'PayPal Name': name,
                    'PayPal Email': x['email'],
                    'Address 1': address_1,
                    'Address 2': address_2 if address_2 else '',
                    'City': city,
                    'Postal Code': postal_code,
                    'State': state if state else '',
                    'Country': country,
                    'Default Payment Method': x['default']
                }

            billing_info.append(data)

        gradient_print("""
 Basic Information:
            Username: {user_name}
            User ID:  {user_id}
            Creation Date:  {creation_date}
            Avatar URL:  {avatar_url}
            Token:  {token}

 Nitro Information:
           Nitro Status:  {has_nitro}
           Expires in: {days_left if has_nitro else 'None'} day(s)

 Contact Information:
 Phone Number:  {phone_number}
 Email:  {email}
""".format(
    user_name=user_name,
    user_id=user_id,
    creation_date=creation_date,
    avatar_url=avatar_url if avatar_id else "",
    token=token,
    has_nitro=has_nitro,
    days_left=days_left if has_nitro else "",
    phone_number=phone_number if phone_number else "",
    email=email if email else ""
),
start_color=(128,128,128), end_color=(255,255,255))

        if len(billing_info) > 0:
            print(f""" Billing Information:""")
            if len(billing_info) == 1:
                for x in billing_info:
                    for key, val in x.items():
                        if not val:
                            continue
                        print(Fore.RESET + '    {:<23}{}{}'.format(key, Fore.CYAN, val))

            else:
                for i, x in enumerate(billing_info):
                    title = f'Payment Method #{i + 1} ({x["Payment Type"]})'
                    print('    ' + title)
                    print('    ' + ('=' * len(title)))
                    for j, (key, val) in enumerate(x.items()):
                        if not val or j == 0:
                            continue
                        print(Fore.RESET + '        {:<23}{}{}'.format(key, Fore.CYAN, val))

                    if i < len(billing_info) - 1:
                        print('\n')

            print('\n')

        gradient_print(f"Account Security:", start_color=(128,128,128), end_color=(255,255,255))
        gradient_print(f"           2FA/MFA Enabled: {mfa_enabled}", start_color=(0,100,0), end_color=(144,238,144))
        gradient_print(f"           Flags: {flags}\n\n", start_color=(0,100,0), end_color=(144,238,144))
        gradient_print(f"           Other:", start_color=(0,100,0), end_color=(144,238,144))
        gradient_print(f"           Locale: {locale} ({language})", start_color=(0,100,0), end_color=(144,238,144))
        gradient_print(f"           Email Verified: {verified}", start_color=(128,128,128), end_color=(255,255,255))

    elif res.status_code == 401:
        gradient_print(f"[-]Invalid token", start_color=(139,0,0), end_color=(255,255,255))
        time.sleep(2)
        return

    else:
        gradient_print("An error occurred while sending request", start_color=(139,0,0), end_color=(255,102,102))
        input()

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
                tokeninfo()          
            else:
                log_with_time("\033[31m[!] Invalid choice \033[0m")
        except ValueError:
            log_with_time("\033[31m[!] Please enter a valid number\033[0m")
        input("\nPress Enter to return to the main menu...\033[0m")

if __name__ == "__main__":
    main()
          