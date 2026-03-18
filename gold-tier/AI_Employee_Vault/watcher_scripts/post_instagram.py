#!/usr/bin/env python3
"""
Instagram Post Helper

Posts to Instagram using Facebook Graph API.
Instagram is owned by Facebook, so we use the same credentials.

Requirements:
1. Instagram Business Account
2. Connected to Facebook Page
3. Facebook Access Token with instagram_basic and instagram_content_publish permissions
"""

import os
import re
import requests
from datetime import datetime
from pathlib import Path

# Configuration
VAULT_PATH = Path("/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault")
APPROVED_PATH = VAULT_PATH / "Approved"
DONE_PATH = VAULT_PATH / "Done"
LOGS_PATH = VAULT_PATH / "Logs"


def check_credentials():
    """Check if Instagram/Facebook credentials are configured"""
    page_id = os.environ.get("FACEBOOK_PAGE_ID", "")
    access_token = os.environ.get("FACEBOOK_ACCESS_TOKEN", "")

    if not page_id or not access_token:
        env_file = VAULT_PATH / ".env"
        if env_file.exists():
            content = env_file.read_text()
            for line in content.strip().split('\n'):
                if line.startswith("FACEBOOK_PAGE_ID="):
                    page_id = line.split("=", 1)[1].strip()
                elif line.startswith("FACEBOOK_ACCESS_TOKEN="):
                    access_token = line.split("=", 1)[1].strip()

    return bool(page_id and access_token), page_id, access_token


def get_instagram_account_id(page_id, access_token):
    """Get Instagram Business Account ID from Facebook Page"""
    url = f"https://graph.facebook.com/v18.0/{page_id}"
    params = {
        "fields": "instagram_business_account",
        "access_token": access_token
    }

    try:
        response = requests.get(url, params=params, timeout=30)
        result = response.json()

        if "instagram_business_account" in result:
            return result["instagram_business_account"]["id"]
        return None
    except Exception as e:
        print(f"Error getting Instagram account: {e}")
        return None


def post_to_instagram(image_url, caption, page_id, access_token):
    """Post image to Instagram via Facebook Graph API"""
    try:
        # Step 1: Create media container
        create_url = f"https://graph.facebook.com/v18.0/{page_id}/media"
        create_params = {
            "image_url": image_url,
            "caption": caption,
            "access_token": access_token
        }

        response = requests.post(create_url, data=create_params, timeout=30)
        result = response.json()

        if "error" in result:
            return {"success": False, "error": result["error"].get("message")}

        creation_id = result.get("id")

        # Step 2: Publish the media
        publish_url = f"https://graph.facebook.com/v18.0/{page_id}/media_publish"
        publish_params = {
            "creation_id": creation_id,
            "access_token": access_token
        }

        response = requests.post(publish_url, data=publish_params, timeout=30)
        result = response.json()

        if "id" in result:
            return {
                "success": True,
                "post_id": result["id"],
                "url": f"https://www.instagram.com/p/{result['id']}"
            }
        else:
            return {"success": False, "error": "Failed to publish"}

    except Exception as e:
        return {"success": False, "error": str(e)}


def parse_instagram_post(filepath: Path) -> dict:
    """Parse Instagram post file"""
    content = filepath.read_text()

    post_data = {
        "filepath": filepath,
        "filename": filepath.name,
        "caption": "",
        "hashtags": [],
        "image_url": None,
    }

    # Parse frontmatter
    frontmatter_match = re.search(r'---\n(.*?)\n---', content, re.DOTALL)
    if frontmatter_match:
        frontmatter = frontmatter_match.group(1)
        platform_match = re.search(r'platform:\s*(\w+)', frontmatter)
        if platform_match and platform_match.group(1) != "instagram":
            post_data["wrong_platform"] = platform_match.group(1)

    # Extract content
    content_match = re.search(r'---\n.*?\n---\n(.*?)$', content, re.DOTALL)
    if content_match:
        post_content = content_match.group(1).strip()
        post_content = re.sub(r'Move to.*to publish.*', '', post_content, flags=re.IGNORECASE)
        post_content = re.sub(r'## Visual.*$', '', post_content, flags=re.DOTALL)

        post_data["caption"] = post_content.strip()
        post_data["hashtags"] = re.findall(r'#(\w+)', post_content)

    return post_data


def move_to_done(filepath: Path, post_result: dict):
    """Move posted file to Done/"""
    content = filepath.read_text()
    metadata = f"""
---
## Posted
- **Posted At:** {datetime.now().strftime("%Y-%m-%dT%H:%M:%S")}
- **Platform:** Instagram
- **Status:** POSTED
- **Post ID:** {post_result.get('post_id', 'N/A')}
- **URL:** {post_result.get('url', 'N/A')}
---
"""
    done_path = DONE_PATH / filepath.name
    done_path.write_text(content + metadata)
    filepath.unlink()
    print(f"📁 Moved to Done/: {filepath.name}")


def log_post_action(filename: str, success: bool, error: str = None):
    """Log to activity log"""
    timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    status = "SUCCESS" if success else "FAILED"
    details = error if error else "Posted successfully"
    log_entry = f"{timestamp} | INSTAGRAM_POST | {filename} | {details}\n"

    log_file = LOGS_PATH / "activity_log.md"
    with open(log_file, "a") as f:
        f.write(log_entry)


def get_approved_instagram_posts() -> list:
    """Get approved Instagram posts"""
    if not APPROVED_PATH.exists():
        return []

    posts = []
    for file in APPROVED_PATH.iterdir():
        if file.is_file() and file.suffix == '.md':
            content = file.read_text()
            if 'platform: instagram' in content:
                posts.append(file)

    return sorted(posts, key=lambda f: f.stat().st_mtime)


def main():
    """Main entry point"""
    print("=" * 60)
    print("📷 INSTAGRAM POST HELPER")
    print("=" * 60)
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Vault: {VAULT_PATH}")
    print("=" * 60)

    # Check credentials
    print("\n🔐 Checking credentials...")
    has_creds, page_id, access_token = check_credentials()

    if not has_creds:
        print("❌ Facebook/Instagram credentials not configured!")
        print("\n📝 Setup:")
        print("1. Connect Instagram to Facebook Page")
        print("2. Add Instagram Graph API to Facebook App")
        print("3. Get token with instagram_basic and instagram_content_publish")
        print("4. Add to .env:")
        print("   FACEBOOK_PAGE_ID=your_page_id")
        print("   FACEBOOK_ACCESS_TOKEN=your_token")
        return

    print(f"✅ Credentials found (Page ID: {page_id[:8]}...)")

    # Get Instagram account
    print("\n📷 Checking Instagram account...")
    ig_account_id = get_instagram_account_id(page_id, access_token)

    if not ig_account_id:
        print("⚠️  Instagram account not connected to Facebook Page!")
        print("\n📝 To connect:")
        print("1. Go to Facebook Page Settings")
        print("2. Click 'Instagram'")
        print("3. Connect your Instagram Business account")
        return

    print(f"✅ Instagram connected (ID: {ig_account_id})")

    # Get approved posts
    posts = get_approved_instagram_posts()

    if not posts:
        print("\n📋 No approved Instagram posts found")
        print("Move posts from Pending_Approval/ to Approved/ first")
        return

    print(f"\n📸 Found {len(posts)} approved Instagram post(s)")

    # Process each post
    for post_file in posts:
        print(f"\n{'='*60}")
        print(f"Processing: {post_file.name}")

        post_data = parse_instagram_post(post_file)

        if post_data.get("wrong_platform"):
            print(f"⚠️  Skipping: Wrong platform ({post_data['wrong_platform']})")
            continue

        print(f"📝 Caption: {post_data['caption'][:100]}...")
        print(f"🏷️  Hashtags: {', '.join(post_data['hashtags'])}")

        # For demo, use placeholder image
        image_url = "https://via.placeholder.com/1080x1080/0066CC/FFFFFF?text=Gold+Tier+AI+Employee"
        print(f"\n🖼️  Using placeholder image: {image_url}")

        # Post to Instagram
        print("\n🔄 Posting to Instagram...")
        result = post_to_instagram(
            image_url,
            post_data['caption'],
            page_id,
            access_token
        )

        if result.get("success"):
            print(f"✅ POSTED SUCCESSFULLY!")
            print(f"📎 Post ID: {result.get('post_id', 'N/A')}")
            print(f"🔗 URL: {result.get('url', 'N/A')}")

            move_to_done(post_file, result)
            log_post_action(post_file.name, True)
        else:
            print(f"❌ POST FAILED: {result.get('error')}")
            log_post_action(post_file.name, False, result.get('error'))

    print("\n" + "=" * 60)
    print("✅ INSTAGRAM POSTING COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
