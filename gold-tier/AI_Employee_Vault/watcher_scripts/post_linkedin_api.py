#!/usr/bin/env python3
"""
Post to LinkedIn using Official API (OAuth 2.0)
No browser needed - direct API call
"""

import requests
import os
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

# Load credentials from .env
load_dotenv(dotenv_path=Path(__file__).parent / ".env")

# LinkedIn OAuth 2.0 Credentials
CLIENT_ID = os.getenv("LINKEDIN_CLIENT_id", "")
CLIENT_SECRET = os.getenv("LINKEDIN_CLIENT_SECRET", "")
ACCESS_TOKEN = os.getenv("LINKEDIN-ACCESS-TOKEN", "")
COMPANY_URN = os.getenv("COMPANY_URN", "")

# LinkedIn API Endpoints
API_BASE = "https://api.linkedin.com/v2"
HEADERS = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "X-Restli-Protocol-Version": "2.0.0",
    "Content-Type": "application/json"
}

def extract_post_content():
    """Extract content from approved LinkedIn post file"""
    approved_path = Path(__file__).parent.parent / "Approved"
    
    # Find latest LINKEDIN_POST file
    posts = list(approved_path.glob("LINKEDIN_POST_*.md"))
    if not posts:
        print("❌ No approved LinkedIn posts found!")
        return None
    
    # Get the most recent post
    post_file = sorted(posts)[-1]
    print(f"📝 Using: {post_file.name}")
    
    # Read and extract content
    content = post_file.read_text()
    
    # Extract post content between "# LinkedIn Post Draft" and "---"
    start = content.find("# LinkedIn Post Draft\n")
    if start == -1:
        print("❌ Could not find post content!")
        return None
    
    start += len("# LinkedIn Post Draft\n")
    end = content.find("\n---\nMove to Approved")
    if end == -1:
        end = len(content)
    
    post_text = content[start:end].strip()
    
    # Remove "## Post Content" header if present
    post_text = post_text.replace("## Post Content\n\n", "")
    
    return post_text, post_file

def post_to_linkedin(text):
    """Post to LinkedIn using API"""
    
    print("\n🚀 Posting to LinkedIn API...")
    print(f"   Access Token: {ACCESS_TOKEN[:20]}...")
    print(f"   Company URN: {COMPANY_URN}")
    print()
    
    # Determine if posting to personal profile or company page
    if COMPANY_URN and COMPANY_URN.startswith("li:page:"):
        # Company page post
        author = COMPANY_URN
        print("📄 Posting to COMPANY PAGE")
    else:
        # Personal profile post
        author = "urn:li:person:YOUR_PERSON_URN"  # Would need person URN
        print("👤 Posting to PERSONAL PROFILE")
    
    # LinkedIn post payload
    payload = {
        "author": author,
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {
                    "text": text
                },
                "shareMediaCategory": "NONE"
            }
        },
        "visibility": {
            "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
        }
    }
    
    # Make API call
    url = f"{API_BASE}/ugcPosts"
    
    try:
        response = requests.post(url, json=payload, headers=HEADERS)
        
        print(f"📡 API Response Status: {response.status_code}")
        
        if response.status_code == 201:
            # Success!
            post_id = response.json().get("id", "Unknown")
            print()
            print("✅ SUCCESS! Posted to LinkedIn!")
            print(f"   Post ID: {post_id}")
            print(f"   URL: https://www.linkedin.com/feed/update/{post_id}")
            return True, post_id
        else:
            # Error
            print()
            print("❌ API Error:")
            print(f"   Status: {response.status_code}")
            print(f"   Response: {response.text}")
            return False, response.text
            
    except Exception as e:
        print(f"❌ Exception: {e}")
        return False, str(e)

def move_to_done(post_file):
    """Move post file to Done folder"""
    done_path = Path(__file__).parent.parent / "Done"
    done_path.mkdir(exist_ok=True)
    
    # Add completion timestamp
    content = post_file.read_text()
    content += f"\n\n---\n## Posted\n- **Posted At:** {datetime.now().isoformat()}\n- **Status:** PUBLISHED\n"
    
    # Move file
    dest = done_path / post_file.name
    dest.write_text(content)
    post_file.unlink()
    
    print(f"📁 Moved to Done/: {dest.name}")

def log_action(success, post_id=""):
    """Log the action"""
    log_file = Path(__file__).parent.parent / "Logs" / "activity_log.md"
    timestamp = datetime.now().isoformat()
    status = "SUCCESS" if success else "FAILED"
    
    with open(log_file, "a") as f:
        f.write(f"{timestamp} | LINKEDIN_API | {status} | Post ID: {post_id}\n")

def main():
    print("╔═══════════════════════════════════════════════════════════╗")
    print("║   📱 LinkedIn API Poster - OAuth 2.0                      ║")
    print("╠═══════════════════════════════════════════════════════════╣")
    print("║   Posting via official LinkedIn API (no browser)          ║")
    print("╚═══════════════════════════════════════════════════════════╝")
    print()
    
    # Check credentials
    if not ACCESS_TOKEN:
        print("❌ ERROR: LINKEDIN-ACCESS-TOKEN not found in .env!")
        return
    
    if len(ACCESS_TOKEN) < 10:
        print("❌ ERROR: Access token seems invalid!")
        return
    
    print("✅ Credentials loaded successfully")
    
    # Extract post content
    result = extract_post_content()
    if not result:
        return
    
    post_text, post_file = result
    
    print("\n📝 Post Content Preview:")
    print("─" * 50)
    print(post_text[:200] + "..." if len(post_text) > 200 else post_text)
    print("─" * 50)
    print()
    
    # Confirm before posting
    confirm = input("🤔 Post to LinkedIn? (yes/no): ").strip().lower()
    if confirm not in ["yes", "y"]:
        print("❌ Cancelled by user")
        return
    
    # Post to LinkedIn
    success, post_id = post_to_linkedin(post_text)
    
    # Log action
    log_action(success, post_id)
    
    # Move to Done if successful
    if success:
        move_to_done(post_file)
        print()
        print("🎉 All done! Check your LinkedIn profile!")
        print(f"🔗 https://www.linkedin.com/feed/update/{post_id}")
    else:
        print()
        print("⚠️  Posting failed. Check error above.")
        print("   File remains in Approved/ for retry")

if __name__ == "__main__":
    main()
