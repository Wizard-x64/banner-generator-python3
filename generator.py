# -*- coding: UTF-8 -*-
# ==============================================================================
# PROJECT: Banner-Generator (Python 3 Edition)
# DESCRIPTION: A tool to create Python scripts that print colorful banners 
#              with a smooth typewriter effect. Now fully supports Python 3.
# ------------------------------------------------------------------------------
# ORIGINAL AUTHOR: KasRoudra (https://github.com/KasRoudra)
# PORTED TO PYTHON 3 BY: Wizard-x64 (https://github.com/Wizard-x64)
# DATE: May 2026
# ------------------------------------------------------------------------------
# LICENSE: GNU General Public License v3.0
# This is a modified version of the original work by KasRoudra.
# ==============================================================================

import os, sys, time, requests
from time import sleep

reset = "\033[0m"
# --- Colors ---
black="\033[0;30m"
red="\033[0;31m"
green="\033[0;32m"
yellow="\033[0;33m"  
blue="\033[0;34m"
purple="\033[0;35m"
cyan="\033[0;36m"
white="\033[0;37m"

# --- Bold Colors ---
bblack="\033[1;30m"
bred="\033[1;31m"
bgreen="\033[1;32m"
byellow="\033[1;33m"
bblue="\033[1;34m"
bpurple="\033[1;35m"
bcyan="\033[1;36m"
bwhite="\033[1;37m"

ask = green + '[' + white + '?' + green + '] '+ yellow
success = green + '[' + white + '√' + green + '] '
error = red + '[' + white + '!' + red + '] '
pw= yellow + '\n[' + white + '+' +yellow + ']'+' Please Wait!'

# Universal clear
os.system('cls' if os.name == 'nt' else 'clear')

logo = blue + '''
██████╗░░█████╗░███╗░░██╗███╗░░██╗███████╗██████╗░
''' + red + '''██╔══██╗██╔══██╗████╗░██║████╗░██║██╔════╝██╔══██╗
██████╦╝███████║██╔██╗██║██╔██╗██║█████╗░░██████╔╝
''' + green + '''██╔══██╗██╔══██║██║╚████║██║╚████║██╔══╝░░██╔══██╗
''' + purple + '''██████╦╝██║░░██║██║░╚███║██║░╚███║███████╗██║░░██║
''' + cyan + '''╚═════╝░╚═╝░░╚═╝╚═╝░░╚══╝╚═╝░░╚══╝╚══════╝╚═╝░░╚═╝
''' + blue + '''░██████╗░███████╗███╗░░██╗███████╗██████╗░░█████╗░████████╗░█████╗░██████╗░
''' + red + '''██╔════╝░██╔════╝████╗░██║██╔════╝██╔══██╗██╔══██╗╚══██╔══╝██╔══██╗██╔══██╗
''' + green + '''██║░░██╗░█████╗░░██╔██╗██║█████╗░░██████╔╝███████║░░░██║░░░██║░░██║██████╔╝
''' + purple + '''██║░░╚██╗██╔══╝░░██║╚████║██╔══╝░░██╔══██╗██╔══██║░░░██║░░░██║░░██║██╔══██╗
''' + cyan + '''╚██████╔╝███████╗██║░╚███║███████╗██║░░██║██║░░██║░░░██║░░░╚█████╔╝██║░░██║
''' + green + '''░╚═════╝░╚══════╝╚═╝░░╚══╝╚══════╝╚═╝░░╚═╝╚═╝░░╚═╝░░░╚═╝░░░░╚════╝░╚═╝░░╚═╝
''' + purple + '''                               █▄▄ █▄█   █▄▀ ▄▀█ █▀ █▀█ █▀█ █░█ █▀▄ █▀█ ▄▀█
''' + cyan + '''                               █▄█ ░█░   █░█ █▀█ ▄█ █▀▄ █▄█ █▄█ █▄▀ █▀▄ █▀█
'''

logoConv = green + '''
  ____                   _            __        ___                  _
 / ___|___  _ ____   __ | |__  _   _  \ \      / (_)______ _ _ __ __| |
| |   / _ \| '_ \ \ / / | '_ \| | | |  \ \ /\ / /| |_  / _` | '__/ _` |
| |__| (_) | | | \ V /  | |_) | |_| |   \ V  V / | |/ / (_| | | | (_| |
 \____\___/|_| |_|\_/   |_.__/ \__, |    \_/\_/  |_/___\__,_|_|  \__,_|
                               |___/
'''

options='''
'''+red+'''
=====================================================================================
||                       ||    '''+purple+''' _   _ _       _   _                                ||
||                       ||    '''+blue+'''| | | (_)     | | | |___  ___ _ __                  ||
||1. Figlet              ||    '''+green+'''| |_| | |_____| | | / __|/ _ \ '__|                 ||
||                       ||    '''+cyan+'''|  _  | |_____| |_| \__ \  __/ |                    ||
||                       ||    '''+yellow+'''|_| |_|_|      \___/|___/\___|_|                    ||
||                       ||    '''+red+'''                                                    ||
=====================================================================================
||                       ||    '''+purple+'''                                                    ||
||                       ||    '''+blue+''' m    m   "           m    m                        ||
||                       ||    '''+green+''' #    # mmm           #    #  mmm    mmm    m mm    ||
||2. Toilet              ||    '''+cyan+''' #mmmm#   #           #    # #   "  #"  #   #"      ||
||                       ||    '''+yellow+''' #    #   #     """   #    #  """m  #""""   #       ||
||                       ||    '''+red+''' #    # mm#mm         "mmmm" "mmm"  "#mm"   #       ||
||                       ||                                                        ||
=====================================================================================
||                       ||   '''+purple+'''  _    _ _   _    _                                  ||
||                       ||   '''+blue+''' | |  | (_) | |  | |                                 ||
||                       ||   '''+green+''' | |__| |_  | |  | |___  ___ _ __                    ||
||3. WebSite             ||   '''+cyan+''' |  __  | | | |  | / __|/ _ \ '__|                   ||
||                       ||   '''+yellow+''' | |  | | | | |__| \__ \  __/ |                      ||
||                       ||   '''+red+''' |_|  |_|_|  \____/|___/\___|_|                      ||
||                       ||                                                        ||
=====================================================================================  
                                  
'''

def slowprint(n):
    for word in n + '\n':
        sys.stdout.write(word)
        sys.stdout.flush()
        time.sleep(0.001)

def writer(logotext, filename):
    """
    Generates a Python 3 script that displays the banner with a typewriter effect.
    The dynamic coloring logic is now safely embedded in the file generation.
    """
    logotext = str(logotext)
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(f'''# -*- coding: UTF-8 -*-
# Generated by Banner-Generator (Python 3 Port)
import sys, time, os

green="\\033[0;32m"
red="\\033[0;31m"
cyan="\\033[0;36m"
yellow="\\033[0;33m"
blue="\\033[0;34m"
purple="\\033[0;35m"
reset="\\033[0m"

logo = r"""{logotext}"""

def slowprint(n):
    for char in n + '\\n':
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.01)

os.system('clear')

lines = logo.splitlines()
colors = [green, red, cyan, yellow, blue, purple]
colored_banner = ""

for i, line in enumerate(lines):
    color = colors[i % len(colors)]
    colored_banner += color + line + "\\n"

slowprint(colored_banner + reset)
''')

    print(("\n" + success + "File saved as " + filename))
    # Using sys.executable ensures it runs with the same Python version used now
    os.system(sys.executable + " " + filename)

def main():
    slowprint(logoConv)
    print((green + "[+]" + yellow + " Choose one of the options:" + options))
    num = input(ask + "Select " + purple + "> ")
    
    while True:
        if num == "1":
            logoword = input("\n" + ask + "Enter word(s) " + purple + "> ")
            if logoword == "":
                print(("\n" + error + "No Input"))
                sleep(2)
                main()
            os.system(f"figlet {logoword} > temp.txt")
            with open("temp.txt", 'r') as file1:
                logotext = file1.read()
            if logotext == "":
                print(("\n" + error + "Error! Figlet not Installed."))
                exit(1)
            os.remove("temp.txt")
            filename = input("\n" + ask + "Output File Name(No spaces!) " + purple + "> ")
            writer(logotext, filename)
            break

        elif num == "2":
            logoword = input("\n" + ask + "Enter word(s) " + purple + "> ")
            if logoword == "":
                print(("\n" + error + "No Input"))
                sleep(2)
                main()
            os.system(f"toilet {logoword} > temp.txt")
            with open("temp.txt", 'r') as file1:
                logotext = file1.read()
            if logotext == "":
                print(("\n" + error + "Error! Toilet not Installed."))
                exit(1)
            os.remove("temp.txt")
            filename = input("\n" + ask + "Output File Name(No spaces!) " + purple + "> ")
            writer(logotext, filename)
            break

        elif num == "3":
            logoword = input("\n" + ask + "Enter word(s) " + purple + "> ")
            if logoword == "":
                main()
            slowprint(pw)
            try:
                logotext = requests.get('https://artii.herokuapp.com/make?text=' + logoword).text
                filename = input("\n" + ask + "Output File Name(No spaces!) " + purple + "> ")
                writer(logotext, filename)
            except:
                print((error + "Connection Error!"))
            break

        elif num == "0":
            exit()
        elif num == "4":
            os.system("xdg-open https://github.com/KasRoudra")
            break
        else:
            print(("\n" + error + "Invalid choice!"))
            sleep(2)
            main()
            break

# --- Program Entry Point ---
if __name__ == "__main__":
    try:
        os.system('clear')
        
        slowprint(logo) 
        main()
        
    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully to avoid Traceback errors
        print(f"\n\n{red}[{white}!{red}] {yellow}Program interrupted by user. Exiting...{reset}")
        try:
            sys.exit(0)
        except SystemExit:
            os._exit(0)
