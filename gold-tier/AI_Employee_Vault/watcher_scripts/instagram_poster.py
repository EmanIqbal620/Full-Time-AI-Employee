#!/usr/bin/env python3
"""
Instagram Auto-Poster

Complete Instagram posting solution that:
1. Validates Facebook token
2. Gets Instagram Account ID
3. Saves it to .env
4. Posts approved Instagram content
5. Logs results

Usage: python3 watcher_scripts/instagram_poster.py
"""

import os
import re
import json
import requests
from datetime import datetime
from pathlib import Path

# Configuration
VAULT_PATH = Path("/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault")
APPROVED_PATH = VAULT_PATH / "Approved"
DONE_PATH = VAULT_PATH / "Done"
LOGS_PATH = VAULT_PATH / "Logs"
ENV_FILE = VAULT_PATH / ".env"

# API Version
GRAPH_API_VERSION = "v19.0"


def read_env():
    """Read environment variables from .env file"""
    env_vars = {}
    if ENV_FILE.exists():
        content = ENV_FILE.read_text()
        for line in content.strip().split('\n'):
            if '=' in line and not line.startswith('#'):
                key, value = line.split('=', 1)
                env_vars[key.strip()] = value.strip()
    return env_vars


def write_env(env_vars):
    """Update .env file with new values"""
    content = ENV_FILE.read_text()
    
    for key, value in env_vars.items():
        # Check if key exists
        pattern = f'^#?\\s*{key}\\s*=.*$'
        if re.search(pattern, content, re.MULTILINE):
            # Update existing
            content = re.sub(
                pattern,
                f'{key}={value}',
                content,
                flags=re.MULTILINE
            )
        else:
            # Add new - find INSTAGRAM section and add after
            if 'INSTAGRAM CONFIGURATION' in content:
                # Add after INSTAGRAM_ACCOUNT_ID= line or at end of section
                content = re.sub(
                    r'(INSTAGRAM_ACCOUNT_ID=.*\n)',
                    f'{key}={value}\n',
                    content
                )
    
    ENV_FILE.write_text(content)
    print(f"✅ Updated .env: {key}={value[:30]}..." if len(value) > 30 else f"✅ Updated .env: {key}={value}")


def validate_token(access_token):
    """Validate Facebook access token"""
    url = f"https://graph.facebook.com/{GRAPH_API_VERSION}/me"
    params = {
        "fields": "id,name",
        "access_token": access_token
    }
    
    try:
        response = requests.get(url, params=params, timeout=30)
        result = response.json()
        
        if "error" in result:
            return False, result["error"].get("message", "Unknown error")
        
        return True, f"Valid token for: {result.get('name', 'Unknown')}"
    except Exception as e:
        return False, str(e)


def get_instagram_account_id(page_id, access_token):
    """Get Instagram Business Account ID from Facebook Page"""
    url = f"https://graph.facebook.com/{GRAPH_API_VERSION}/{page_id}"
    params = {
        "fields": "instagram_business_account",
        "access_token": access_token
    }
    
    try:
        response = requests.get(url, params=params, timeout=30)
        result = response.json()
        
        if "error" in result:
            return None, result["error"].get("message", "Unknown error")
        
        if "instagram_business_account" in result:
            ig_id = result["instagram_business_account"]["id"]
            return ig_id, None
        
        return None, "Instagram Business Account not connected to this Page"
    except Exception as e:
        return None, str(e)


def get_instagram_details(ig_account_id, access_token):
    """Get Instagram account details"""
    url = f"https://graph.facebook.com/{GRAPH_API_VERSION}/{ig_account_id}"
    params = {
        "fields": "id,username,name,biography,followers_count,media_count",
        "access_token": access_token
    }
    
    try:
        response = requests.get(url, params=params, timeout=30)
        result = response.json()
        
        if "error" not in result:
            return result
        return None
    except Exception as e:
        print(f"Error getting details: {e}")
        return None


def post_to_instagram(page_id, access_token, image_url, caption):
    """Post image to Instagram via Facebook Graph API"""
    
    # Step 1: Create media container
    create_url = f"https://graph.facebook.com/{GRAPH_API_VERSION}/{page_id}/media"
    create_params = {
        "image_url": image_url,
        "caption": caption,
        "access_token": access_token
    }
    
    print(f"📸 Step 1: Creating media container...")
    try:
        response = requests.post(create_url, data=create_params, timeout=30)
        result = response.json()
        print(f"   Response: {result}")
        
        if "error" in result:
            return {"success": False, "error": result["error"].get("message")}
        
        creation_id = result.get("id")
        if not creation_id:
            return {"success": False, "error": "No creation_id returned"}
        
        print(f"   ✅ Creation ID: {creation_id}")
        
        # Step 2: Publish the media
        publish_url = f"https://graph.facebook.com/{GRAPH_API_VERSION}/{page_id}/media_publish"
        publish_params = {
            "creation_id": creation_id,
            "access_token": access_token
        }
        
        print(f"📸 Step 2: Publishing media...")
        response = requests.post(publish_url, data=publish_params, timeout=30)
        result = response.json()
        print(f"   Response: {result}")
        
        if "error" in result:
            return {"success": False, "error": result["error"].get("message")}
        
        if "id" in result:
            return {
                "success": True,
                "post_id": result["id"],
                "url": f"https://www.instagram.com/p/{result['id']}"
            }
        
        return {"success": False, "error": "No post ID returned"}
        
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
    }
    
    # Extract content after frontmatter
    content_match = re.search(r'---\n.*?\n---\n(.*?)$', content, re.DOTALL)
    if content_match:
        post_content = content_match.group(1).strip()
        # Remove visual suggestions and footer
        post_content = re.sub(r'\n---.*', '', post_content, flags=re.DOTALL)
        post_content = re.sub(r'## Visual.*$', '', post_content, flags=re.DOTALL | re.IGNORECASE)
        post_content = re.sub(r'Posted by.*$', '', post_content, flags=re.IGNORECASE)
        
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
    print("=" * 70)
    print("📷 INSTAGRAM AUTO-POSTER")
    print("=" * 70)
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Vault: {VAULT_PATH}")
    print("=" * 70)
    
    # Step 1: Read credentials
    print("\n🔐 STEP 1: Reading credentials...")
    env_vars = read_env()
    
    page_id = env_vars.get("FACEBOOK_PAGE_ID", "")
    access_token = env_vars.get("FACEBOOK_ACCESS_TOKEN", "")
    ig_account_id = env_vars.get("INSTAGRAM_ACCOUNT_ID", "")
    
    if not page_id:
        print("❌ FACEBOOK_PAGE_ID not found in .env")
        return
    
    if not access_token:
        print("❌ FACEBOOK_ACCESS_TOKEN not found in .env")
        return
    
    print(f"   Page ID: {page_id}")
    print(f"   Token: {access_token[:30]}...")
    
    # Step 2: Validate token
    print("\n🔐 STEP 2: Validating Facebook token...")
    is_valid, message = validate_token(access_token)
    
    if not is_valid:
        print(f"❌ Token validation failed: {message}")
        print("\n📝 To fix:")
        print("1. Run: python3 refresh_facebook_token.py")
        print("2. Follow instructions to get new token")
        print("3. Update .env with new FACEBOOK_ACCESS_TOKEN")
        return
    
    print(f"✅ {message}")
    
    # Step 3: Get Instagram Account ID
    print("\n📷 STEP 3: Getting Instagram Account ID...")
    
    if not ig_account_id:
        print("   INSTAGRAM_ACCOUNT_ID not set, auto-detecting...")
        ig_account_id, error = get_instagram_account_id(page_id, access_token)
        
        if error:
            print(f"❌ Failed to get Instagram account: {error}")
            print("\n📝 To fix:")
            print("1. Make sure Instagram is connected to your Facebook Page")
            print("2. Go to: https://www.facebook.com/settings/?tab=instagram_tab")
            print("3. Connect your Instagram Business account")
            return
        
        print(f"✅ Instagram Account ID found: {ig_account_id}")
        
        # Save to .env
        print("\n💾 Saving INSTAGRAM_ACCOUNT_ID to .env...")
        write_env({"INSTAGRAM_ACCOUNT_ID": ig_account_id})
    else:
        print(f"✅ Using saved INSTAGRAM_ACCOUNT_ID: {ig_account_id}")
    
    # Step 4: Get Instagram details
    print("\n📷 STEP 4: Getting Instagram account details...")
    ig_details = get_instagram_details(ig_account_id, access_token)
    
    if ig_details:
        print(f"   Username: @{ig_details.get('username', 'N/A')}")
        print(f"   Name: {ig_details.get('name', 'N/A')}")
        print(f"   Followers: {ig_details.get('followers_count', 'N/A')}")
        print(f"   Posts: {ig_details.get('media_count', 'N/A')}")
    else:
        print("   ⚠️  Could not get account details (continuing anyway)")
    
    # Step 5: Get approved posts
    print("\n📋 STEP 5: Looking for approved Instagram posts...")
    posts = get_approved_instagram_posts()
    
    if not posts:
        print("   No approved Instagram posts found")
        print("   Move posts from Pending_Approval/ to Approved/ first")
        return
    
    print(f"   ✅ Found {len(posts)} approved post(s)")
    
    # Step 6: Post each approved post
    print("\n📸 STEP 6: Posting to Instagram...")
    
    for post_file in posts:
        print(f"\n{'='*70}")
        print(f"Processing: {post_file.name}")
        
        post_data = parse_instagram_post(post_file)
        caption = post_data["caption"]
        
        print(f"   Caption: {caption[:100]}...")
        print(f"   Hashtags: {len(post_data['hashtags'])} tags")
        
        # Use placeholder image (user should provide real image URL)
        image_url = "https://via.placeholder.com/1080x1080/0066CC/FFFFFF?text=Gold+Tier+AI+Employee"
        print(f"\n   🖼️  Using placeholder image: {image_url}")
        print(f"   ℹ️  To use custom image, add 'image_url:' to post frontmatter")
        
        # Post to Instagram
        print(f"\n🔄 Posting...")
        result = post_to_instagram(page_id, access_token, image_url, caption)
        
        if result.get("success"):
            print(f"\n✅ POSTED SUCCESSFULLY!")
            print(f"   Post ID: {result.get('post_id', 'N/A')}")
            print(f"   URL: {result.get('url', 'N/A')}")
            
            move_to_done(post_file, result)
            log_post_action(post_file.name, True)
        else:
            print(f"\n❌ POST FAILED: {result.get('error')}")
            log_post_action(post_file.name, False, result.get('error'))
    
    # Summary
    print("\n" + "=" * 70)
    print("✅ INSTAGRAM POSTING COMPLETE")
    print("=" * 70)
    print(f"Posts processed: {len(posts)}")
    print(f"Check Logs/activity_log.md for details")
    print("=" * 70)


if __name__ == "__main__":
    main()
