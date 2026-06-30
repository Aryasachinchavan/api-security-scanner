def check_sensitive_data(response):
    print("\n[Data Exposure Check]")

    sensitive_keywords = ["password", "token", "secret", "api_key"]

    for keyword in sensitive_keywords:
        if keyword in response.text.lower():
            print(f"❌ Sensitive data found: {keyword}")
            return

    print("✅ No obvious sensitive data exposed")
