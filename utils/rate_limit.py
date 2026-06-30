import requests

def check_rate_limit(url):
    print("\n[Rate Limit Check]")

    success_count = 0

    for i in range(10):
        r = requests.get(url)
        if r.status_code == 200:
            success_count += 1

    if success_count == 10:
        print("❌ No rate limiting detected")
    else:
        print("✅ Rate limiting present")
