# API Security Scanner

A lightweight Python tool that performs basic security checks against a target API endpoint — authentication enforcement, sensitive data exposure, and rate limiting.

> ⚠️ **Use only against APIs you own or have explicit permission to test**, or against services designed for testing (like httpbin.org or jsonplaceholder.typicode.com). Running this against third-party systems without authorization may violate their terms of service or applicable law.

## Features

- **Authentication Check** — flags endpoints that return data without requiring authentication
- **Sensitive Data Exposure Check** — scans response bodies for leaked keywords like `password`, `token`, `secret`, `api_key`
- **Rate Limit Check** — sends repeated requests to detect missing rate limiting
- **Report Logging** — appends scan results to `report.txt`

## Installation

```bash
git clone https://github.com/<your-username>/api-security-scanner.git
cd api-security-scanner
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python3 scanner.py --url https://your-api.example.com/endpoint
```

Or run interactively:

```bash
python3 scanner.py
Enter API URL: https://your-api.example.com/endpoint
```

## Example Scans

### 1. Vulnerable local test API
A deliberately insecure local Flask API with no auth and a leaked `api_key`, used to demonstrate the scanner catching real issues.

```bash
python3 scanner.py --url http://localhost:8000/api/test
```

![Vulnerable local scan](screenshots/1.png)

### 2. Secured endpoint (httpbin basic-auth)
A properly authenticated endpoint — every check passes.

```bash
python3 scanner.py --url https://httpbin.org/basic-auth/user/pass
```

![Auth-protected scan](screenshots/2.png)

### 3. httpbin GET endpoint
A public test endpoint with no auth or rate limiting.

```bash
python3 scanner.py --url https://httpbin.org/get
```

![httpbin GET scan](screenshots/3.png)

### 4. JSONPlaceholder fake REST API
Another public, scan-safe test API.

```bash
python3 scanner.py --url https://jsonplaceholder.typicode.com/posts/1
```

![JSONPlaceholder scan](screenshots/4.png)

### 5. Report Output
All scan results are logged to `report.txt`.

![Report output](screenshots/5.png)

## Project Structure

```
api-security-scanner/
├── scanner.py
├── requirements.txt
├── report.txt
├── README.md
├── screenshots/
│   ├── 1.png
│   ├── 2.png
│   ├── 3.png
│   ├── 4.png
│   └── 5.png
└── utils/
    ├── __init__.py
    ├── auth_check.py
    ├── data_exposure.py
    └── rate_limit.py
```

## Roadmap

- [ ] Support for custom headers / auth tokens
- [ ] JSON-formatted report output
- [ ] CORS misconfiguration check
- [ ] Configurable rate limit threshold

## Disclaimer

This tool is for educational purposes and authorized security testing only. The author is not responsible for misuse.
