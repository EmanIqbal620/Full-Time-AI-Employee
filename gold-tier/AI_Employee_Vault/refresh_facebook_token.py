#!/usr/bin/env python3
"""
Facebook Token Refresh Helper

This script helps you get a new Facebook Page Access Token for Instagram posting.
Run this when your token expires (approximately every 60 days for long-lived tokens).

Usage: python3 refresh_facebook_token.py
"""

import webbrowser
from pathlib import Path

VAULT_PATH = Path("/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault")
ENV_FILE = VAULT_PATH / ".env"

print("=" * 70)
print("🔄 FACEBOOK/INSTAGRAM TOKEN REFRESH HELPER")
print("=" * 70)
print()
print("Your Facebook Access Token has expired or needs Instagram permissions.")
print("Follow these steps to get a new token:")
print()
print("=" * 70)
print("STEP 1: Open Facebook Graph API Explorer")
print("=" * 70)
print()
print("🔗 URL: https://developers.facebook.com/tools/explorer/")
print()
print("1. Click the URL above (or copy/paste to browser)")
print("2. Select your app: AI1 (App ID: 2017491802524075)")
print("   If you don't see it, create a new app")
print()
print("=" * 70)
print("STEP 2: Generate New Token with Instagram Permissions")
print("=" * 70)
print()
print("1. Click 'Get Token' button (top right)")
print("2. Select 'Get Page Access Token'")
print("3. Select your Facebook Page: 1005346609334031")
print("4. IMPORTANT: Grant these permissions:")
print("   ✅ pages_manage_posts")
print("   ✅ pages_read_engagement")
print("   ✅ instagram_basic")
print("   ✅ instagram_content_publish")
print()
print("5. Click 'Continue' and approve permissions")
print()
print("=" * 70)
print("STEP 3: Copy Your New Token")
print("=" * 70)
print()
print("1. The token will appear in the 'Access Token' field")
print("2. It starts with: EAA...")
print("3. Click the copy icon or select and copy the entire token")
print("4. It should be a long string (100+ characters)")
print()
print("=" * 70)
print("STEP 4: Your Page ID")
print("=" * 70)
print()
print("Your Facebook Page ID: 1005346609334031")
print("Page URL: https://www.facebook.com/1005346609334031")
print()
print("=" * 70)
print("STEP 5: Update .env File")
print("=" * 70)
print()
print(f"File to edit: {ENV_FILE}")
print()
print("Find and update this line:")
print("  FACEBOOK_ACCESS_TOKEN=EAA...[paste your new token here]")
print()
print("Replace the entire token (keep FACEBOOK_ACCESS_TOKEN=)")
print()
print("=" * 70)
print("STEP 6: Connect Instagram to Facebook (if not done)")
print("=" * 70)
print()
print("1. Go to: https://www.facebook.com/settings/?tab=instagram_tab")
print("2. Click 'Connect Account'")
print("3. Log in to your Instagram Business account")
print("4. If you don't have Business account:")
print("   - Open Instagram app")
print("   - Settings → Account → Switch to Professional")
print("   - Choose 'Business'")
print()
print("=" * 70)
print("STEP 7: Test Instagram Posting")
print("=" * 70)
print()
print("After updating .env, run:")
print("  python3 watcher_scripts/instagram_poster.py")
print()
print("This will:")
print("1. Validate your new token")
print("2. Auto-detect Instagram Account ID")
print("3. Save it to .env")
print("4. Post your approved Instagram content")
print()
print("=" * 70)
print("QUICK LINKS")
print("=" * 70)
print()
print("🔗 Graph API Explorer: https://developers.facebook.com/tools/explorer/")
print("🔗 Your Facebook Page: https://www.facebook.com/1005346609334031")
print("🔗 Instagram Settings: https://www.facebook.com/settings/?tab=instagram_tab")
print("🔗 Access Token Tool: https://developers.facebook.com/tools/access_token/")
print()
print("=" * 70)

# Open the Graph API Explorer in browser
print("\n🌐 Opening Facebook Graph API Explorer in your browser...")
try:
    webbrowser.open("https://developers.facebook.com/tools/explorer/")
    print("✅ Browser opened!")
except Exception as e:
    print(f"⚠️  Could not open browser: {e}")
    print("   Please copy the URL above and paste in your browser")

print("\n" + "=" * 70)
print("NEXT STEPS")
print("=" * 70)
print()
print("1. Get your new token from Graph API Explorer")
print("2. Update .env file with new FACEBOOK_ACCESS_TOKEN")
print("3. Run: python3 watcher_scripts/instagram_poster.py")
print()
print("Press Enter after you've updated the .env file to test...")
input()

# Show current .env content
print("\n" + "=" * 70)
print("CURRENT .ENV FILE (Facebook/Instagram section)")
print("=" * 70)

if ENV_FILE.exists():
    content = ENV_FILE.read_text()
    in_section = False
    for line in content.split('\n'):
        if 'FACEBOOK API CONFIGURATION' in line:
            in_section = True
        if in_section:
            print(line)
            if 'INSTAGRAM' in line and '=' in line:
                break

print("\n" + "=" * 70)
print("TO EDIT .ENV FILE")
print("=" * 70)
print(f"\nRun: nano {ENV_FILE}")
print("\n1. Find FACEBOOK_ACCESS_TOKEN line")
print("2. Replace old token with new one")
print("3. Save: Ctrl+X, Y, Enter")
print("\nThen run: python3 watcher_scripts/instagram_poster.py")
print("=" * 70)
