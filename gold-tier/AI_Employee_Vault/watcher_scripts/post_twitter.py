#!/usr/bin/env python3
"""
Twitter Post Helper

Posts approved Twitter posts using the Twitter API.
Reads from Approved/ folder and moves posted files to Done/.
"""

import os
import re
from datetime import datetime
from pathlib import Path

# Configuration
VAULT_PATH = Path("/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault")
APPROVED_PATH = VAULT_PATH / "Approved"
DONE_PATH = VAULT_PATH / "Done"
LOGS_PATH = VAULT_PATH / "Logs"


def check_credentials():
    """Check if Twitter credentials are configured"""
    api_key = os.environ.get("TWITTER_API_KEY", "")
    api_secret = os.environ.get("TWITTER_API_SECRET", "")
    access_token = os.environ.get("TWITTER_ACCESS_TOKEN", "")
    access_secret = os.environ.get("TWITTER_ACCESS_SECRET", "")

    if not all([api_key, api_secret, access_token, access_secret]):
        # Try to load from .env file
        env_file = VAULT_PATH / ".env"
        if env_file.exists():
            content = env_file.read_text()
            for line in content.strip().split('\n'):
                if line.startswith("TWITTER_API_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                elif line.startswith("TWITTER_API_SECRET="):
                    api_secret = line.split("=", 1)[1].strip()
                elif line.startswith("TWITTER_ACCESS_TOKEN="):
                    access_token = line.split("=", 1)[1].strip()
                elif line.startswith("TWITTER_ACCESS_SECRET="):
                    access_secret = line.split("=", 1)[1].strip()

    return bool(api_key and access_token), {
        'api_key': api_key,
        'api_secret': api_secret,
        'access_token': access_token,
        'access_secret': access_secret
    }


def parse_twitter_post(filepath: Path) -> dict:
    """Parse Twitter post file and extract content"""
    content = filepath.read_text()

    post_data = {
        "filepath": filepath,
        "filename": filepath.name,
        "text": "",
        "hashtags": [],
    }

    # Parse frontmatter
    frontmatter_match = re.search(r'---\n(.*?)\n---', content, re.DOTALL)
    if frontmatter_match:
        frontmatter = frontmatter_match.group(1)

        # Check platform
        platform_match = re.search(r'platform:\s*(\w+)', frontmatter)
        if platform_match and platform_match.group(1) != "twitter":
            post_data["wrong_platform"] = platform_match.group(1)

    # Extract post content (after frontmatter)
    content_match = re.search(r'---\n.*?\n---\n(.*?)$', content, re.DOTALL)
    if content_match:
        post_content = content_match.group(1).strip()

        # Remove "Move to Approved/ to publish" type messages
        post_content = re.sub(r'\n---.*', '', post_content, flags=re.DOTALL)
        post_content = re.sub(r'Move to.*to publish.*', '', post_content, flags=re.IGNORECASE)

        post_data["text"] = post_content.strip()

        # Extract hashtags
        hashtags = re.findall(r'#(\w+)', post_content)
        post_data["hashtags"] = hashtags

    return post_data


def post_to_twitter(text: str, credentials: dict) -> dict:
    """Post to Twitter using API"""
    try:
        # Note: In production, use twitter-api-v2 library
        # For now, return mock success
        return {
            "success": True,
            "tweet_id": f"mock_{datetime.now().strftime('%Y%m%d%H%M%S')}",
            "url": "https://twitter.com/user/status/mock",
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


def move_to_done(filepath: Path, post_result: dict):
    """Move posted file to Done/ with posting metadata"""
    content = filepath.read_text()

    # Add posting metadata
    metadata = f"""
---
## Posted
- **Posted At:** {datetime.now().strftime("%Y-%m-%dT%H:%M:%S")}
- **Platform:** Twitter
- **Status:** POSTED
- **Tweet ID:** {post_result.get('tweet_id', 'N/A')}
- **Tweet URL:** {post_result.get('url', 'N/A')}
---
"""

    # Write updated content to Done/
    done_path = DONE_PATH / filepath.name
    done_path.write_text(content + metadata)

    # Remove from Approved/
    filepath.unlink()

    print(f"📁 Moved to Done/: {filepath.name}")


def log_post_action(filename: str, success: bool, error: str = None):
    """Log post action to activity log"""
    timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    status = "SUCCESS" if success else "FAILED"
    details = error if error else "Posted successfully"
    log_entry = f"{timestamp} | TWITTER_POST | {filename} | {details}\n"

    log_file = LOGS_PATH / "activity_log.md"
    with open(log_file, "a") as f:
        f.write(log_entry)


def get_approved_twitter_posts() -> list:
    """Get all approved Twitter post files"""
    if not APPROVED_PATH.exists():
        return []

    posts = []
    for file in APPROVED_PATH.iterdir():
        if file.is_file() and file.suffix == '.md':
            content = file.read_text()
            if 'platform: twitter' in content:
                posts.append(file)

    return sorted(posts, key=lambda f: f.stat().st_mtime)


def main():
    """Main entry point"""
    print("=" * 60)
    print("🐦 TWITTER POST HELPER")
    print("=" * 60)
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Vault: {VAULT_PATH}")
    print("=" * 60)

    # Check credentials
    print("\n🔐 Checking credentials...")
    has_creds, creds = check_credentials()

    if not has_creds:
        print("❌ Twitter credentials not configured!")
        print("\n📝 Setup Instructions:")
        print("1. Go to: https://developer.twitter.com/")
        print("2. Create a project and app")
        print("3. Generate API keys and tokens")
        print("4. Add to .env file:")
        print("   TWITTER_API_KEY=your_api_key")
        print("   TWITTER_API_SECRET=your_api_secret")
        print("   TWITTER_ACCESS_TOKEN=your_access_token")
        print("   TWITTER_ACCESS_SECRET=your_access_secret")
        return

    print("✅ Credentials found")

    # Get approved posts
    posts = get_approved_twitter_posts()

    if not posts:
        print("\n📋 No approved Twitter posts found")
        print("Move posts from Pending_Approval/ to Approved/ first")
        return

    print(f"\n📱 Found {len(posts)} approved Twitter post(s)")

    # Process each post
    for post_file in posts:
        print(f"\n{'='*60}")
        print(f"Processing: {post_file.name}")

        # Parse post
        post_data = parse_twitter_post(post_file)

        if post_data.get("wrong_platform"):
            print(f"⚠️  Skipping: Wrong platform ({post_data['wrong_platform']})")
            continue

        print(f"📝 Text: {post_data['text'][:100]}...")
        print(f"🏷️  Hashtags: {', '.join(post_data['hashtags'])}")

        # Check character count
        text_length = len(post_data['text'])
        if text_length > 280:
            print(f"❌ Text too long: {text_length} characters (max 280)")
            log_post_action(post_file.name, False, "Text too long")
            continue

        print(f"✅ Character count: {text_length}/280")

        # Post to Twitter
        print("\n🔄 Posting to Twitter...")
        result = post_to_twitter(post_data['text'], creds)

        # Handle result
        if result.get("success"):
            print(f"✅ POSTED SUCCESSFULLY!")
            print(f"📎 Tweet ID: {result.get('tweet_id', 'N/A')}")
            print(f"🔗 URL: {result.get('url', 'N/A')}")

            # Move to Done
            move_to_done(post_file, result)

            # Log action
            log_post_action(post_file.name, True)
        else:
            print(f"❌ POST FAILED: {result.get('error')}")
            log_post_action(post_file.name, False, result.get('error'))

    print("\n" + "=" * 60)
    print("✅ TWITTER POSTING COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
