#!/usr/bin/env python3
"""
LinkedIn OAuth 2.0 Token Generator
Run this once to get your access token, then save it to .env
"""

import webbrowser
import http.server
import socketserver
from urllib.parse import parse_qs, urlparse
import requests
import os
from dotenv import load_dotenv

load_dotenv()

# LinkedIn OAuth settings
CLIENT_ID = os.getenv("LINKEDIN_CLIENT_ID", "")
CLIENT_SECRET = os.getenv("LINKEDIN_CLIENT_SECRET", "")
REDIRECT_URI = "http://localhost:8080"
SCOPE = "w_member_social r_basicprofile"

def get_authorization_url():
    """Generate LinkedIn authorization URL"""
    auth_url = "https://www.linkedin.com/oauth/v2/authorization"
    params = {
        "response_type": "code",
        "client_id": CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "scope": SCOPE,
        "state": "random_state_string"
    }
    query = "&".join([f"{k}={v}" for k, v in params.items()])
    return f"{auth_url}?{query}"

def exchange_code_for_token(auth_code):
    """Exchange authorization code for access token"""
    token_url = "https://www.linkedin.com/oauth/v2/accessToken"
    data = {
        "grant_type": "authorization_code",
        "code": auth_code,
        "redirect_uri": REDIRECT_URI,
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET
    }
    response = requests.post(token_url, data=data)
    return response.json()

def get_person_urn(access_token):
    """Get the person URN for posting"""
    url = "https://api.linkedin.com/rest/me"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "X-Restli-Protocol-Version": "2.0.0",
        "LinkedIn-Version": "202602"
    }
    response = requests.get(url, headers=headers)
    data = response.json()
    return data.get("id")

class CallbackHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        global auth_code
        query_components = parse_qs(urlparse(self.path).query)
        auth_code = query_components.get("code", [""])[0]
        
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"""
        <html>
            <head><title>LinkedIn Auth Complete</title></head>
            <body>
                <h1>✅ Authentication Successful!</h1>
                <p>You can close this window and return to the terminal.</p>
            </body>
        </html>
        """)
        self.server.should_continue = False

def main():
    global auth_code
    auth_code = None
    
    print("🔐 LinkedIn OAuth 2.0 Token Generator")
    print("=" * 50)
    
    if not CLIENT_ID or not CLIENT_SECRET:
        print("\n❌ Error: LINKEDIN_CLIENT_ID and LINKEDIN_CLIENT_SECRET not set!")
        print("\n📝 Setup Instructions:")
        print("1. Go to https://www.linkedin.com/developers/")
        print("2. Create an app for your Company Page")
        print("3. Go to 'Auth' tab and copy Client ID and Client Secret")
        print("4. Add to .env file:")
        print("   LINKEDIN_CLIENT_ID=your_client_id")
        print("   LINKEDIN_CLIENT_SECRET=your_client_secret")
        return
    
    # Step 1: Open authorization URL
    auth_url = get_authorization_url()
    print(f"\n🌐 Opening LinkedIn authorization page...")
    print(f"URL: {auth_url[:80]}...")
    
    webbrowser.open(auth_url)
    
    # Step 2: Start local server to catch callback
    print("\n⏳ Waiting for you to authorize...")
    print("👉 Click 'Allow' on the LinkedIn page")
    
    PORT = 8080
    with socketserver.TCPServer(("", PORT), CallbackHandler) as httpd:
        httpd.should_continue = True
        while httpd.should_continue and auth_code is None:
            httpd.handle_request()
    
    if not auth_code:
        print("\n❌ Authorization failed or cancelled")
        return
    
    print(f"\n✅ Authorization code received!")
    
    # Step 3: Exchange code for token
    print("\n🔄 Exchanging code for access token...")
    token_data = exchange_code_for_token(auth_code)
    
    if "access_token" not in token_data:
        print(f"\n❌ Error getting token: {token_data}")
        return
    
    access_token = token_data["access_token"]
    expires_in = token_data.get("expires_in", 604800)  # 60 days default
    
    print(f"\n✅ Access Token Received!")
    print(f"⏰ Expires in: {expires_in} seconds ({expires_in // 86400} days)")
    
    # Step 4: Get Person URN
    print("\n👤 Getting your LinkedIn profile URN...")
    person_urn = get_person_urn(access_token)
    
    if person_urn:
        print(f"✅ Person URN: urn:li:person:{person_urn}")
    else:
        print("⚠️ Could not get Person URN (will use default)")
        person_urn = ""
    
    # Step 5: Save to .env
    print("\n💾 Saving credentials to .env file...")
    
    env_file = os.path.join(os.path.dirname(__file__), ".env")
    
    # Read existing .env or create new
    existing_content = ""
    if os.path.exists(env_file):
        with open(env_file, "r") as f:
            existing_content = f.read()
    
    # Update or add new values
    lines = existing_content.split("\n")
    new_lines = []
    updated = {"LINKEDIN_ACCESS_TOKEN": False, "LINKEDIN_PERSON_URN": False}
    
    for line in lines:
        if line.startswith("LINKEDIN_ACCESS_TOKEN="):
            new_lines.append(f'LINKEDIN_ACCESS_TOKEN="{access_token}"')
            updated["LINKEDIN_ACCESS_TOKEN"] = True
        elif line.startswith("LINKEDIN_PERSON_URN="):
            new_lines.append(f'LINKEDIN_PERSON_URN="urn:li:person:{person_urn}"')
            updated["LINKEDIN_PERSON_URN"] = True
        else:
            new_lines.append(line)
    
    # Add missing values
    if not updated["LINKEDIN_ACCESS_TOKEN"]:
        new_lines.append(f'LINKEDIN_ACCESS_TOKEN="{access_token}"')
    if not updated["LINKEDIN_PERSON_URN"] and person_urn:
        new_lines.append(f'LINKEDIN_PERSON_URN="urn:li:person:{person_urn}"')
    
    # Write back
    with open(env_file, "w") as f:
        f.write("\n".join(new_lines))
    
    print(f"\n✅ Saved to: {env_file}")
    print("\n" + "=" * 50)
    print("🎉 Setup Complete!")
    print("=" * 50)
    print(f"\n📝 Your credentials:")
    print(f"   Access Token: {access_token[:20]}...")
    print(f"   Person URN: urn:li:person:{person_urn}")
    print(f"\n🚀 Now you can post to LinkedIn using:")
    print(f"   python3 linkedin_api_poster.py")
    print(f"\n⚠️ Token expires in {expires_in // 86400} days")
    print(f"   Run this script again to refresh when needed")

if __name__ == "__main__":
    main()
