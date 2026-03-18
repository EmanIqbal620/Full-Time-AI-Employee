#!/usr/bin/env python3
"""Post to LinkedIn Company Page using OAuth 2.0 API"""

import requests
import os
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv(dotenv_path=Path(__file__).parent / ".env")

ACCESS_TOKEN = os.getenv("LINKEDIN-ACCESS-TOKEN", "")
COMPANY_URN = os.getenv("COMPANY_URN", "")

print("╔═══════════════════════════════════════════════════════════╗")
print("║   🏢 POSTING TO LINKEDIN COMPANY PAGE                    ║")
print("╠═══════════════════════════════════════════════════════════╣")
print("║   Using OAuth 2.0 API (Official Method)                  ║")
print("╚═══════════════════════════════════════════════════════════╝")
print()

post_text = """🚀 Excited to share an update on our AI Employee initiative!

We are developing autonomous AI-powered systems to support real business operations, working 24/7 to assist with tasks such as invoice processing, payment approvals, customer communications, and dashboard updates.

Key capabilities include:
• Autonomous task monitoring and triage
• Smart approval workflows for financial decisions
• Professional communication drafting
• Real-time activity logging and audit trails
• Dashboard updates and metrics tracking

The goal is to enable human teams to focus on strategic work, while AI handles routine operations efficiently and consistently.

Target business outcomes:
✓ Response times within 24 hours
✓ Invoice payment rates above 90%
✓ Optimized software costs under $500 per month

#AIEmployee #FutureOfWork #Automation #BusinessEfficiency #DigitalTransformation"""

print(f"📡 Company URN: {COMPANY_URN}")
print(f"🔑 Access Token: {ACCESS_TOKEN[:30]}...")
print()

API_BASE = "https://api.linkedin.com/v2"
HEADERS = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "X-Restli-Protocol-Version": "2.0.0",
    "Content-Type": "application/json"
}

payload = {
    "author": COMPANY_URN,
    "lifecycleState": "PUBLISHED",
    "specificContent": {
        "com.linkedin.ugc.ShareContent": {
            "shareCommentary": {"text": post_text},
            "shareMediaCategory": "NONE"
        }
    },
    "visibility": {
        "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
    }
}

print("🚀 Posting to LinkedIn Company Page API...")
url = f"{API_BASE}/ugcPosts"
response = requests.post(url, json=payload, headers=HEADERS)
print(f"📡 API Response: {response.status_code}")

if response.status_code == 201:
    post_id = response.json().get("id", "")
    print()
    print("✅✅✅ SUCCESS! POSTED TO COMPANY PAGE! ✅✅✅")
    print(f"   Post ID: {post_id}")
    print(f"   URL: https://www.linkedin.com/feed/update/{post_id}")
    
    log_file = Path(__file__).parent.parent / "Logs" / "activity_log.md"
    with open(log_file, "a") as f:
        f.write(f"{datetime.now().isoformat()} | LINKEDIN_COMPANY | SUCCESS | {post_id}\n")
    
    print()
    print("🎉 Check your company page now!")
else:
    print()
    print("❌ API Error:")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.text[:300]}")
