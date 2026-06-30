import requests
import argparse
from colorama import Fore, init

from utils.auth_check import check_auth
from utils.data_exposure import check_sensitive_data
from utils.rate_limit import check_rate_limit

init(autoreset=True)

def scan_api(url):
    print(Fore.CYAN + f"\n[+] Scanning API: {url}\n")

    try:
        response = requests.get(url)
        print(Fore.GREEN + f"[+] Status Code: {response.status_code}")

        check_auth(response)
        check_sensitive_data(response)
        check_rate_limit(url)

        save_report(url, response.status_code)

    except Exception as e:
        print(Fore.RED + f"[ERROR] {e}")

def save_report(url, status):
    with open("report.txt", "a") as f:
        f.write(f"URL: {url} | Status: {status}\n")

def main():
    parser = argparse.ArgumentParser(description="API Security Scanner")
    parser.add_argument("--url", help="Target API URL")

    args = parser.parse_args()

    if args.url:
        scan_api(args.url)
    else:
        url = input("Enter API URL: ")
        scan_api(url)

if __name__ == "__main__":
    main()
