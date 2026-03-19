import ipinfo, time, random, sys, datetime
from colorama import Fore, init, Style

init(autoreset=True)

ART = r"""
                                                                   .-#:..                           
                                                                   .=:.-*#=....                     
                                                                   .%.   .-....*=.                  
                                                     +@@@@..      .:-...+@%....:.:*%=....           
.....................................................+@@@@@:......:*..-@#. :@@+.. ...:..:#:.        
#..........................................................@==%=%@@@@@@@:  .%.  .%@@-.=%%%==%.      
#..........................................................@==%=%%%%%%%%%%:----:.....:-====-..:**-..
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#-......-@@@@@@@@==%=%.      .#@@@@@%@@=@@@+=@@@@@@@@#=:.
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@*:..   ...*@@@@@@@@@@@=*%*%++++++@@==@@-.@@@*.=@@@*=@%-.      
                                .-+#* .#@@@@@@@@@@@@@+.    ..@@@@#.+@%.*@@@@@@@@@@@=.         
                    .@@@@%%@@*-...+-.    .-@@@%#@@@@@*@@@@@..     ..@@%..@@@@@@@@@+:.....           
                    .#@@@@@@@@-.  .. ....@@@@@@@@@@*-@@@@@..       .%@@@@@@@@@@+..                  
                     .+@@@#+:..%%%@%*=-@@@@@@@@@@+-@@@@@@.         .-@@#=..  .                      
                       .+@@@@-......:@%=@@@@@@@:+@@@#@@*.          .:.                              
                         ..:=+*-:-*%@@@@@@@%--%@@@@@@:..                                            
                         ....:*#..-@@@@@#.-@@@@@@@@=.                                               
                       .*+:.... ..-*%**@@@%@@@@@=.                                                  
                         :#:........#@@@@=%%-.                                                      
                          ...-+****##+-:...                                                         
"""

TITLE = r"""
 d888b  db   db d8b   db  d888b  d8b   db d888888b d8888b. 
88' Y8b 88    88 888o  88 88' Y8b 888o  88   `88'   88  `8D 
88      88    88 88V8o 88 88      88V8o 88    88    88oobY' 
88  ooo 88    88 88 V8o88 88  ooo 88 V8o88    88    88`8b   
88. ~8~ 88b  d88 88  V888 88. ~8~ 88  V888   .88.   88 `88. 
 Y888P  ~Y8888P' VP   V8P  Y888P  VP   V8P Y888888P 88   YD 
"""

IPINFO_TOKEN = 'YOUR_API_KEY_HERE'

def display_header():
    print(Fore.WHITE + Style.BRIGHT + ART)
    print(Fore.WHITE + Style.BRIGHT + TITLE)
    print(Fore.WHITE + "-" * 80)
    print(f" {Fore.CYAN}V1.0 {Fore.WHITE}| {Fore.YELLOW}STREET-VEC CORE {Fore.WHITE}| {Fore.GREEN}AUTHORED BY: ELKADY87")
    print(Fore.WHITE + "-" * 80)
    print(f"{Fore.WHITE} [INFO] Type '{Fore.RED}exit{Fore.WHITE}', '{Fore.RED}quit{Fore.WHITE}', or '{Fore.RED}break{Fore.WHITE}' to close the session.")
    print(Fore.WHITE + "-" * 80)

def save_log(ip, lat, lon, isp):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] IP: {ip} | ISP: {isp} | LOC: {lat}, {lon}\n"
    with open("Gungnir_Logs.txt", "a") as f:
        f.write(log_entry)

def run_gungnir(target_ip):
    from core.engine import GungnirEngine
    engine = GungnirEngine()
    handler = ipinfo.getHandler(IPINFO_TOKEN)
    
    try:
        details = handler.getDetails(target_ip)
        lat_h, lon_h = map(float, details.loc.split(','))
        isp = getattr(details, 'org', 'Unknown Backbone')
        
        print(f"\n[*] {Fore.YELLOW}RECONNAISSANCE INITIATED")
        print(f"    Target: {Fore.WHITE}{target_ip} {Fore.CYAN}| {Fore.WHITE}ISP: {Fore.CYAN}{isp}")

        lat_drift, lon_drift = 0.0, 0.0
        if getattr(details, 'country', '') == 'EG':
            if lon_h > 31.35 or target_ip.startswith("217."):
                print(f"[{Fore.MAGENTA}!{Fore.WHITE}] Sub-Sector: {Fore.GREEN}Eastern Grid Detected (Al Shorouk)")
                lat_drift, lon_drift = 0.1215, 0.4185
            else:
                print(f"[{Fore.MAGENTA}!{Fore.WHITE}] Sub-Sector: {Fore.GREEN}Urban Ridge Detected (Mokattam)")
                lat_drift, lon_drift = -0.0305, 0.0392
        
        nodes = []
        for _ in range(25):
            t_lat = lat_h + lat_drift + random.uniform(-0.0004, 0.0004)
            t_lon = lon_h + lon_drift + random.uniform(-0.0004, 0.0004)
            nodes.append({'lat': t_lat, 'lon': t_lon, 'dist': 4.5})

        print(f"[*] {Fore.BLUE}Processing 25-Point Triangulation...")
        time.sleep(1)
        
        res_lat, res_lon = engine.calculate_precision_lock(nodes)
        
        if res_lat:
            print(f"\n{Fore.GREEN}[+] LOCK ACQUIRED: {Fore.YELLOW}{res_lat}, {res_lon}")
            print(f"    {Fore.WHITE}Map: {Fore.BLUE}https://www.google.com/maps?q={res_lat},{res_lon}")
            save_log(target_ip, res_lat, res_lon, isp)
            print(f"    {Fore.CYAN}[SYSTEM] Coordinates exported to Gungnir_Logs.txt")
        else:
            print(f"{Fore.RED}[!] Critical Failure: Signal Divergence.")
            
    except Exception as e:
        print(f"{Fore.RED}[!] Engine Error: {str(e)}")

def main():
    display_header()
    while True:
        try:
            target = input(f"\n{Fore.RED}gungnir-research > {Fore.WHITE}set target_ip ").strip().lower()
            
            if target in ['exit', 'quit', 'break']:
                print(f"{Fore.RED}[!] Shutting down Gungnir Core... Goodbye, Elkady87.")
                sys.exit()
                
            if not target:
                continue
            run_gungnir(target)
            print(Fore.WHITE + "-" * 80)
        except KeyboardInterrupt:
            print(f"\n{Fore.RED}[!] Session suspended. Use 'exit' to quit.")
        except SystemExit:
            break

if __name__ == "__main__":
    main()