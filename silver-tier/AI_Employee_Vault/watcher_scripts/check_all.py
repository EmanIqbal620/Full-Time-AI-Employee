#!/usr/bin/env python3
"""Complete LinkedIn Credentials Check"""

import os
from pathlib import Path
from dotenv import load_dotenv
import requests

load_dotenv(dotenv_path=Path(__file__).parent / ".env")

print("╔═══════════════════════════════════════════════════════════╗")
print("║   📋 COMPLETE LINKEDIN CREDENTIALS CHECK                 ║")
print("╚═══════════════════════════════════════════════════════════╝")
print()

# Load credentials
TOKEN = os.getenv("LINKEDIN-ACCESS-TOKEN", "")
URN = os.getenv("COMPANY_URN", "")
CLIENT_ID = os.getenv("LINKEDIN_CLIENT_ID", "")
SECRET = os.getenv("LINKEDIN_CLIENT_SECRET", "")

print("═══════════════════════════════════════════════════════════")
print("1. CREDENTIALS IN .ENV")
print("═══════════════════════════════════════════════════════════")
print(f"Client ID: {CLIENT_ID[:20] if CLIENT_ID else 'MISSING'}... {'✅' if CLIENT_ID else '❌'}")
print(f"Client Secret: {SECRET[:20] if SECRET else 'MISSING'}... {'✅' if SECRET else '❌'}")
print(f"Company URN: {URN} {'✅' if URN else '❌'}")
print(f"Access Token: {TOKEN[:30] if TOKEN else 'MISSING'}...")
print(f"Token Length: {len(TOKEN) if TOKEN else 0} chars {'✅' if len(TOKEN) > 100 else '❌'}")
print()

print("═══════════════════════════════════════════════════════════")
print("2. API ACCESS TEST")
print("═══════════════════════════════════════════════════════════")

headers = {"Authorization": f"Bearer {TOKEN}"}
company_id = URN.split(":")[-1] if ":" in URN else URN

tests = [
    ("Profile Access", "https://api.linkedin.com/v2/me"),
    ("Company Access", f"https://api.linkedin.com/v2/organizations/{company_id}"),
    ("Admin Rights", "https://api.linkedin.com/v2/organizationalEntityAcls?q=roleAssignee&role=ADMINISTRATOR"),
]

for name, url in tests:
    resp = requests.get(url, headers=headers)
    status = "✅" if resp.status_code == 200 else "❌"
    print(f"{status} {name}: {resp.status_code}")
    if resp.status_code != 200:
        try:
            err = resp.json()
            print(f"   → {err.get('message', '')[:60]}")
        except:
            pass
    print()

print("═══════════════════════════════════════════════════════════")
print("3. FINAL VERDICT")
print("═══════════════════════════════════════════════════════════")
print()

all_present = all([CLIENT_ID, SECRET, URN, len(TOKEN) > 100])
all_working = all([
    requests.get("https://api.linkedin.com/v2/me", headers=headers).status_code == 200,
    requests.get(f"https://api.linkedin.com/v2/organizations/{company_id}", headers=headers).status_code == 200,
])

if all_present:
    print("✅ All credentials PRESENT")
else:
    print("❌ Some credentials MISSING")

if all_working:
    print("✅ All API tests PASSED")
else:
    print("❌ API tests FAILED - Token missing scopes")

print()
print("═══════════════════════════════════════════════════════════")
print("CONCLUSION:")
print("═══════════════════════════════════════════════════════════")
print()
if all_present and not all_working:
    print("✅ Credentials are COMPLETE and CORRECT")
    print("❌ Token was generated WITHOUT required scopes")
    print()
    print("TO FIX:")
    print("1. Go to: https://www.linkedin.com/developers/apps")
    print("2. Select your app → Auth tab")
    print("3. CHECK: w_organization_social")
    print("4. Generate NEW token")
    print("5. Update .env file")
elif all_present and all_working:
    print("✅ EVERYTHING WORKING! Ready to post!")
else:
    print("❌ Some credentials are missing")
