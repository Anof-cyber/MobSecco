import argparse
from MobSecco.colors import color as col
import sys
from MobSecco.MobSecco import MOBSECCO



def header():
    VERSION = __import__('MobSecco').__version__
    print(
        col.WARNING +
        rf"""
  __  __         _      _____                        
 |  \/  |       | |    / ____|                       
 | \  / |  ___  | |__ | (___    ___   ___  ___  ___  
 | |\/| | / _ \ | '_ \ \___ \  / _ \ / __|/ __|/ _ \ 
 | |  | || (_) || |_) |____) ||  __/| (__| (__| (_) |
 |_|  |_| \___/ |_.__/|_____/  \___| \___|\___|\___/ 
 {VERSION}
 --
 Clonning Cordova Mobile Application
 (c) Sourav Kalal (AnoF-Cyber)
"""
        + col.ENDC,
        file=sys.stderr
    )




def argument():
    parser = argparse.ArgumentParser(description="Extract and clone Cordova Mobile Applications")

    subparsers = parser.add_subparsers(dest="command", required=True)

    # clone subcommand
    clone_parser = subparsers.add_parser("clone", help="Clone APK and rebuild Android Cordova app")
    clone_parser.add_argument("-f", "--file", required=True, help="Path to the APK file", type=str)

    # web subcommand
    web_parser = subparsers.add_parser("web", help="Run Cordova app in browser")
    web_parser.add_argument("-f", "--file", required=True, help="Path to the APK file", type=str
    )

    return parser.parse_args()




def main():
    header()
    args = argument()

    apk_tool = MOBSECCO(args.file)

    if args.command == "clone":
        apk_tool.clone()

    elif args.command == "web":
        apk_tool.web()

