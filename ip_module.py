import requests

def get_ip_info(ip_address):
    """
    Takes an IP address, sends it to a free geolocation API,
    and returns the location data.
    """
    print(f"[*] Investigating IP: {ip_address}...")

    # Using a free service called ip-api.com
    url = f"http://ip-api.com/json/{ip_address}"

    try:
        # Fetch the data from the URL first
        response = requests.get(url)
        # THEN parse the JSON response
        data = response.json()

        if data['status'] == 'success':
            print("\n[+] Target located")
            print(f"Country: {data['country']}")
            print(f"City:    {data['city']}")
            print(f"ISP:     {data['isp']}")
            return data
        else:
            print("\n[-] Unable to locate information for this IP address")
            return None

    except Exception as e:
        print(f"\n[!] Error: {e}")
        return None

# Test using Google's public DNS IP
# if __name__ == "__main__":
#     target = "8.8.8.8"
#     get_ip_info(target)