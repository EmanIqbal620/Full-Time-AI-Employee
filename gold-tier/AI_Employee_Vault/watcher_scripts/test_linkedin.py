#!/usr/bin/env python3
"""Final LinkedIn API Diagnosis"""

import requests
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(dotenv_path=Path(__file__).parent / ".env")

TOKEN = os.getenv("LINKEDIN-ACCESS-TOKEN", "")
URN = os.getenv("COMPANY_URN", "")

print("╔═══════════════════════════════════════════════════════════╗")
print("║   🔍 FINAL DIAGNOSIS - LINKEDIN API                      ║")
print("╚═══════════════════════════════════════════════════════════╝")
print()
print(f"Token: {TOKEN[:30]}...")
print(f"URN: {URN}")
print()

headers = {"Authorization": f"Bearer {TOKEN}"}

# Test all endpoints
print("🔍 What can this token access?")
print()

tests = [
    ("Profile", "https://api.linkedin.com/v2/me"),
    ("Company", f"https://api.linkedin.com/v2/organizations/{URN.split(':')[-1]}"),
    ("Admin Access", "https://api.linkedin.com/v2/organizationalEntityAcls?q=roleAssignee&role=ADMINISTRATOR"),
]

for name, url in tests:
    resp = requests.get(url, headers=headers)
    status = "✅" if resp.status_code == 200 else "❌"
    print(f"{status} {name}: {resp.status_code}")
    if resp.status_code != 200:
        try:
            err = resp.json()
            print(f"   → {err.get('message', '')}")
        except:
            pass
    print()

print("═══════════════════════════════════════════════════════════")
print()
print("If all tests show ❌, the token is missing scopes.")
print()
print("To fix:")
print("1. Go to: https://www.linkedin.com/developers/apps")
print("2. Select your app → Auth tab")
print("3. CHECK: w_organization_social")
print("4. Generate NEW token")
print("5. Share new token")
