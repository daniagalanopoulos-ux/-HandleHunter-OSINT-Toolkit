import requests

def check_username(username):
    """
    Checks if a given username exists on various platforms.

    Note on LinkedIn & Facebook:
    - LinkedIn returns 999 and Facebook returns 302/login redirects for bots.
    - We mark them as MANUAL CHECK and provide the direct URL for the user to verify.
    """
    print(f"[*] Hunting for username: {username}...")

    sites = {
        "GitHub":    f"https://github.com/{username}",
        "Reddit":    f"https://www.reddit.com/user/{username}",
        "Pinterest": f"https://www.pinterest.com/{username}/",
        "LinkedIn":  f"https://www.linkedin.com/in/{username}",
        "Facebook":  f"https://www.facebook.com/{username}",
    }

    # Platforms known to block automated requests regardless of headers
    BLOCKED_PLATFORMS = {"LinkedIn", "Facebook"}

    results = {}

    # Spoof a real browser User-Agent to improve success rate on open platforms
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        )
    }

    for site, url in sites.items():

        # LinkedIn and Facebook block bots — skip the request and flag for manual check
        if site in BLOCKED_PLATFORMS:
            results[site] = {
                "status": "MANUAL CHECK",
                "url": url,
                "note": f"{site} blocks automated lookups. Visit the URL manually."
            }
            continue

        try:
            response = requests.get(url, headers=headers, timeout=5, allow_redirects=True)

            if response.status_code == 200:
                results[site] = {"status": "FOUND", "url": url}
            elif response.status_code == 404:
                results[site] = {"status": "NOT FOUND", "url": url}
            else:
                results[site] = {
                    "status": "ERROR",
                    "url": url,
                    "note": f"HTTP {response.status_code}"
                }

        except Exception:
            results[site] = {"status": "ERROR", "url": url}

    return results


# Testing our code
# if __name__ == "__main__":
#     target = "torvalds"
#     import json
#     print(json.dumps(check_username(target), indent=2))