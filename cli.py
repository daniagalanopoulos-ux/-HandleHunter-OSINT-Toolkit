import argparse
# We import our exact same "Brain" modules
from ip_module import get_ip_info
from username_module import check_username
from email_module import check_email_domain

def main():
    # Set up the command line argument parser
    parser = argparse.ArgumentParser(
        description="🕵️ HandleHunter OSINT Toolkit - Command Line Interface"
    )
    
    # Create the flags the user can type in the terminal
    parser.add_argument("-i", "--ip", help="Target IP address to investigate")
    parser.add_argument("-u", "--user", help="Target username to hunt")
    parser.add_argument("-e", "--email", help="Target email domain to profile")
    
    # Read what the user typed
    args = parser.parse_args()
    
    # If no arguments were provided, show the help menu
    if not any(vars(args).values()):
        parser.print_help()
        return

    # IP INVESTIGATOR
    if args.ip:
        print("\n" + "="*40)
        print("🌐 INITIALIZING IP INVESTIGATOR")
        print("="*40)
        result = get_ip_info(args.ip)
        if result:
            print(f"\n[+] SUCCESS: Target Located")
            print(f"    Country: {result['country']}")
            print(f"    City:    {result['city']}")
            print(f"    ISP:     {result['isp']}")
        else:
            print(f"\n[-] ERROR: Could not locate IP.")

    # USERNAME HUNTER
    if args.user:
        print("\n" + "="*40)
        print("👤 INITIALIZING USERNAME HUNTER")
        print("="*40)
        results = check_username(args.user)
        for site, data in results.items():
            if data['status'] == "FOUND":
                print(f"[+] {site}: FOUND ({data['url']})")
            elif data['status'] == "NOT FOUND":
                print(f"[-] {site}: Not Found")
            else:
                print(f"[!] {site}: Connection Error")

    # EMAIL PROFILER
    if args.email:
        print("\n" + "="*40)
        print("📧 INITIALIZING EMAIL PROFILER")
        print("="*40)
        result = check_email_domain(args.email)
        if result['status'] == "SUCCESS":
            print(f"\n[+] SUCCESS: Domain Extracted ({result['domain']})")
            print("    Mail Exchange (MX) Records:")
            for mx in result['mx_records']:
                print(f"    - {mx}")
        else:
            print(f"\n[-] ERROR: {result['message']}")

if __name__ == "__main__":
    main()