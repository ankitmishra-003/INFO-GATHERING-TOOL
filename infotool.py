import sys
import socket
import requests
import json

def get_ip_address(domain):
    """Get IP address of a given domain"""
    try:
        ip_address = socket.gethostbyname(domain)
        return ip_address
    except socket.gaierror:
        print("Error: Invalid domain or unable to resolve IP address.")
        sys.exit(1)

def get_location_info(ip_address):
    """Fetch location details using ipinfo.io API"""
    try:
        response = requests.get(f"https://ipinfo.io/{ip_address}/json")
        if response.status_code == 200:
            return response.json()
        else:
            print("Error: Unable to fetch location details.")
            sys.exit(1)
    except requests.exceptions.RequestException as e:
        print(f"Request Error: {e}")
        sys.exit(1)

def main():
    if len(sys.argv) != 2:
        print("Usage: python infotool.py <websiteurl>")
        sys.exit(1)
    
    website = sys.argv[1]
    print(f"Fetching information for: {website}\n")
    
    ip_address = get_ip_address(website)
    print(f"IP Address: {ip_address}\n")
    
    location_info = get_location_info(ip_address)
    
    formatted_json = json.dumps(location_info, indent=4)
    print("Location Details:")
    print(formatted_json)

if __name__ == "__main__":
    main()
