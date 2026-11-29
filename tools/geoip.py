import os
import subprocess
import socket
import concurrent.futures
import platform
import requests
from rgbprint import gradient_print

menu = r"""
            ________     __                __             
           /  _/ __ \   / /   ____  ____  / /____  ______ 
           / // /_/ /  / /   / __ \/ __ \/ //_/ / / / __ \
         _/ // ____/  / /___/ /_/ / /_/ / ,< / /_/ / /_/ /
        /___/_/      /_____/\____/\____/_/|_|\__,_/ .___/ 
                                                 /_/      
"""
menu2 = """
[0] Back to main
[1] IP Info
[2] Port Scan
[3] Reverse DNS
"""

def ip_info(ip_address):
    response = requests.get(f'http://ip-api.com/json/{ip_address}')
    
    if response.status_code == 200:
        data = response.json()
        
        if data['status'] == 'success':
            pays = data.get('country', 'N/A')
            ville = data.get('city', 'N/A')
            region = data.get('regionName', 'N/A')
            zip_code = data.get('zip', 'N/A')
            isp = data.get('isp', 'N/A')
            fuseau = data.get('timezone', 'N/A')
            lat = data.get('lat', 0)
            lon = data.get('lon', 0)
            maps_url = f"https://www.google.com/maps/search/?api=1&query={lat},{lon}"
            
            result = {
                "IP": ip_address,
                "Pays": pays,
                "Ville": ville,
                "Région": region,
                "ZIP": zip_code,
                "ISP": isp,
                "Fuseau horaire": fuseau,
                "Latitude": lat,
                "Longitude": lon,
                "Google Maps": maps_url
            }
            
            for key, value in result.items():
                gradient_print(f"{key} : {value}", start_color=(128,128,128), end_color=(255,255,255))

        else:
            gradient_print("Please check the IP address and try again..", start_color=(139,0,0), end_color=(255,102,102))

    else:
        gradient_print("Please try again later **(API)**.", start_color=(139,0,0), end_color=(255,102,102))

def scan_port(ip_address, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((ip_address, port))
        sock.close()
        return port if result == 0 else None
    except Exception:
        return None
        
def port_scan(ip_address):
    open_ports = []
    gradient_print(f"\n{'=' * 60}\nScanning ports on {ip_address}... This may take a while.\n{'=' * 60}", start_color=(139,0,0), end_color=(255,102,102))

    with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
        futures = {executor.submit(scan_port, ip_address, port): port for port in range(1, 1025)}
        for future in concurrent.futures.as_completed(futures):
            port = futures[future]
            if future.result():
                open_ports.append(port)
                gradient_print(f"Port {port} is open", start_color=(139,0,0), end_color=(255,102,102))


    if open_ports:
        gradient_print(f"\n{'=' * 60}\nOPEN PORTS ON {ip_address}\n{'=' * 60}", start_color=(139,0,0), end_color=(255,102,102))

        gradient_print(f"Open Ports: {open_ports}", start_color=(139,0,0), end_color=(255,102,102))

    else:
        gradient_print(f"No open ports found on {ip_address}.", start_color=(139,0,0), end_color=(255,102,102))


def reverse_dns(ip_address):
    try:
        result = subprocess.run(['nslookup', ip_address], capture_output=True, text=True)
        gradient_print(f"\n{'=' * 60}\nREVERSE DNS LOOKUP {ip_address}\n{'=' * 60}",
                   start_color=(128,128,128), end_color=(255,255,255))

        gradient_print(result.stdout, start_color=(128,128,128), end_color=(255,255,255))

    except FileNotFoundError:
        gradient_print("The 'nslookup' command was not found.",
                   start_color=(128,128,128), end_color=(255,255,255))

    except Exception as e:
        gradient_print(f"An error has occurred: {e}",
                   start_color=(128,128,128), end_color=(255,255,255))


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
                ip_address = input("\033[31mAdresse IP >> \033[0m")
                os.system('cls' if os.name == 'nt' else 'clear')
                gradient_print(menu, start_color=(0,0,0), end_color=(255,255,255))
                ip_info(ip_address)
            elif choice == 2:
                ip_address = input("\033[31mAdresse IP >> \033[0m")
                os.system('cls' if os.name == 'nt' else 'clear')
                gradient_print(menu, start_color=(0,0,0), end_color=(255,255,255))
                port_scan(ip_address)
            elif choice == 3:
                ip_address = input("\033[31mAdresse IP >> \033[0m")
                os.system('cls' if os.name == 'nt' else 'clear')
                gradient_print(menu, start_color=(0,0,0), end_color=(255,255,255))
                reverse_dns(ip_address)
            else:
                print("\033[31m[!]\033[0m Invalid choice \033[31m[!]\033[0m")
        except ValueError:
            print("\033[31mPlease enter a valid number\033[0m")
        input("\n\033[31mPress Enter to return to the menu...\033[0m")

if __name__ == "__main__":
    main()
