def check_auth(response):
    print("\n[Auth Check]")

    if response.status_code == 200:
        print("❌ No authentication required (Possible vulnerability)")
    elif response.status_code == 401:
        print("✅ Authentication required")
    else:
        print("⚠️ Unexpected response")
