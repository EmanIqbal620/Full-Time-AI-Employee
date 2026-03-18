#!/usr/bin/env python3
"""
Social Poster

Posts approved social media content to Twitter and Facebook.
Reads from Approved/ folder and moves posted files to Done/.
"""

import os
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

# Configuration
VAULT_PATH = Path("/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault")
APPROVED_PATH = VAULT_PATH / "Approved"
DONE_PATH = VAULT_PATH / "Done"
LOGS_PATH = VAULT_PATH / "Logs"

# Twitter API Configuration (from environment)
TWITTER_API_KEY = os.environ.get("TWITTER_API_KEY", "")
TWITTER_API_SECRET = os.environ.get("TWITTER_API_SECRET", "")
TWITTER_ACCESS_TOKEN = os.environ.get("TWITTER_ACCESS_TOKEN", "")
TWITTER_ACCESS_SECRET = os.environ.get("TWITTER_ACCESS_SECRET", "")

# Facebook API Configuration (from environment)
FACEBOOK_PAGE_ID = os.environ.get("FACEBOOK_PAGE_ID", "")
FACEBOOK_ACCESS_TOKEN = os.environ.get("FACEBOOK_ACCESS_TOKEN", "")


def parse_post_file(filepath: Path) -> Dict:
    """Parse a post file and extract metadata and content"""
    content = filepath.read_text()
    
    post_data = {
        "filepath": filepath,
        "filename": filepath.name,
        "type": "unknown",
        "platform": "unknown",
        "status": "unknown",
        "content": "",
        "hashtags": [],
        "created": None
    }
    
    # Parse frontmatter
    frontmatter_match = re.search(r'---\n(.*?)\n---', content, re.DOTALL)
    if frontmatter_match:
        frontmatter = frontmatter_match.group(1)
        
        # Extract metadata
        type_match = re.search(r'type:\s*(\w+)', frontmatter)
        if type_match:
            post_data["type"] = type_match.group(1)
        
        platform_match = re.search(r'platform:\s*(\w+)', frontmatter)
        if platform_match:
            post_data["platform"] = platform_match.group(1)
        
        status_match = re.search(r'status:\s*(\w+)', frontmatter)
        if status_match:
            post_data["status"] = status_match.group(1)
        
        created_match = re.search(r'created:\s*([\d\-T:]+)', frontmatter)
        if created_match:
            post_data["created"] = created_match.group(1)
    
    # Extract post content (after frontmatter)
    content_match = re.search(r'---\n.*?\n---\n(.*?)$', content, re.DOTALL)
    if content_match:
        post_content = content_match.group(1).strip()
        
        # Remove "Move to Approved/ to publish" type messages
        post_content = re.sub(r'\n---.*', '', post_content, flags=re.DOTALL)
        post_content = re.sub(r'Move to.*to publish.*', '', post_content, flags=re.IGNORECASE)
        
        post_data["content"] = post_content.strip()
        
        # Extract hashtags
        hashtags = re.findall(r'#(\w+)', post_content)
        post_data["hashtags"] = hashtags
    
    return post_data


def post_to_twitter(post_data: Dict) -> bool:
    """
    Post content to Twitter using tweepy.
    Returns True if successful, False otherwise.
    """
    if not all([TWITTER_API_KEY, TWITTER_API_SECRET, TWITTER_ACCESS_TOKEN, TWITTER_ACCESS_SECRET]):
        print("⚠️  Twitter API credentials not configured. Skipping Twitter post.")
        print("   Set TWITTER_API_KEY, TWITTER_API_SECRET, TWITTER_ACCESS_TOKEN, TWITTER_ACCESS_SECRET")
        return False
    
    try:
        import tweepy
        
        # Authenticate
        auth = tweepy.OAuthHandler(TWITTER_API_KEY, TWITTER_API_SECRET)
        auth.set_access_token(TWITTER_ACCESS_TOKEN, TWITTER_ACCESS_SECRET)
        api = tweepy.API(auth)
        
        # Prepare tweet content
        content = post_data["content"]
        
        # Add hashtags if not already in content
        for hashtag in post_data.get("hashtags", []):
            if f"#{hashtag}" not in content:
                content += f" #{hashtag}"
        
        # Truncate to 280 characters if needed
        if len(content) > 280:
            content = content[:277] + "..."
        
        # Post tweet
        api.update_status(content)
        
        print(f"✅ Posted to Twitter: {post_data['filename']}")
        return True
        
    except ImportError:
        print("⚠️  tweepy not installed. Install with: pip install tweepy")
        return False
    except Exception as e:
        print(f"❌ Twitter post failed: {e}")
        return False


def post_to_facebook(post_data: Dict) -> bool:
    """
    Post content to Facebook using Graph API.
    Returns True if successful, False otherwise.
    """
    if not all([FACEBOOK_PAGE_ID, FACEBOOK_ACCESS_TOKEN]):
        print("⚠️  Facebook API credentials not configured. Skipping Facebook post.")
        print("   Set FACEBOOK_PAGE_ID and FACEBOOK_ACCESS_TOKEN")
        return False
    
    try:
        import requests
        
        # Prepare post content
        content = post_data["content"]
        
        # Facebook Graph API endpoint
        url = f"https://graph.facebook.com/{FACEBOOK_PAGE_ID}/feed"
        
        params = {
            "message": content,
            "access_token": FACEBOOK_ACCESS_TOKEN
        }
        
        # Post to Facebook
        response = requests.post(url, data=params)
        response.raise_for_status()
        
        result = response.json()
        if "id" in result:
            print(f"✅ Posted to Facebook: {post_data['filename']} (Post ID: {result['id']})")
            return True
        else:
            print(f"❌ Facebook post failed: {result}")
            return False
        
    except ImportError:
        print("⚠️  requests not installed. Install with: pip install requests")
        return False
    except Exception as e:
        print(f"❌ Facebook post failed: {e}")
        return False


def move_to_done(filepath: Path, post_result: Dict):
    """Move posted file to Done/ with posting metadata"""
    content = filepath.read_text()
    
    # Add posting metadata
    metadata = f"""
---
## Posted
- **Posted At:** {datetime.now().strftime("%Y-%m-%dT%H:%M:%S")}
- **Platforms:** {', '.join(post_result.get('platforms', []))}
- **Status:** POSTED
{json.dumps(post_result, indent=2, default=str)}
---
"""
    
    # Write updated content to Done/
    done_path = DONE_PATH / filepath.name
    done_path.write_text(content + metadata)
    
    # Remove from Approved/
    filepath.unlink()
    
    print(f"📁 Moved to Done/: {filepath.name}")


def log_post_action(platform: str, filename: str, success: bool):
    """Log post action to activity log"""
    timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    status = "SUCCESS" if success else "FAILED"
    log_entry = f"{timestamp} | SOCIAL_POST | {filename} | Posted to {platform}: {status}\n"
    
    log_file = LOGS_PATH / "activity_log.md"
    with open(log_file, "a") as f:
        f.write(log_entry)


def get_approved_posts() -> List[Path]:
    """Get all approved post files"""
    if not APPROVED_PATH.exists():
        return []
    
    posts = []
    for file in APPROVED_PATH.iterdir():
        if file.is_file() and file.suffix == '.md':
            # Check if it's a social media post
            content = file.read_text()
            if 'platform:' in content and any(p in content for p in ['twitter', 'facebook', 'linkedin']):
                posts.append(file)
    
    return sorted(posts, key=lambda f: f.stat().st_mtime)


def process_posts(platform: Optional[str] = None) -> Dict:
    """Process all approved posts"""
    results = {
        "processed": 0,
        "twitter_posts": 0,
        "facebook_posts": 0,
        "successful": 0,
        "failed": 0,
        "posts": []
    }
    
    posts = get_approved_posts()
    
    if not posts:
        print("No approved posts found")
        return results
    
    print(f"\n📱 Found {len(posts)} approved post(s)")
    
    for post_file in posts:
        print(f"\n{'='*60}")
        print(f"Processing: {post_file.name}")
        
        # Parse post
        post_data = parse_post_file(post_file)
        post_result = {
            "filename": post_file.name,
            "platforms": [],
            "twitter_success": False,
            "facebook_success": False,
            "error": None
        }
        
        try:
            # Post to Twitter
            if post_data["platform"] == "twitter" and (platform is None or platform == "twitter"):
                print(f"🐦 Posting to Twitter...")
                success = post_to_twitter(post_data)
                post_result["twitter_success"] = success
                post_result["platforms"].append("twitter")
                results["twitter_posts"] += 1
                log_post_action("twitter", post_file.name, success)
                
                if success:
                    results["successful"] += 1
                else:
                    results["failed"] += 1
                    post_result["error"] = "Twitter post failed"
            
            # Post to Facebook
            elif post_data["platform"] == "facebook" and (platform is None or platform == "facebook"):
                print(f"📘 Posting to Facebook...")
                success = post_to_facebook(post_data)
                post_result["facebook_success"] = success
                post_result["platforms"].append("facebook")
                results["facebook_posts"] += 1
                log_post_action("facebook", post_file.name, success)
                
                if success:
                    results["successful"] += 1
                else:
                    results["failed"] += 1
                    post_result["error"] = "Facebook post failed"
            
            # Move to Done if successful
            if post_result.get("twitter_success") or post_result.get("facebook_success"):
                move_to_done(post_file, post_result)
                results["processed"] += 1
            
            results["posts"].append(post_result)
            
        except Exception as e:
            print(f"❌ Error processing {post_file.name}: {e}")
            post_result["error"] = str(e)
            results["failed"] += 1
            results["posts"].append(post_result)
            log_post_action(post_data["platform"], post_file.name, False)
    
    return results


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Social Media Poster")
    parser.add_argument("--platform", choices=["twitter", "facebook"], help="Post to specific platform")
    parser.add_argument("--status", action="store_true", help="Show pending posts")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be posted without posting")
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("📱 SOCIAL MEDIA POSTER")
    print("=" * 60)
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Vault: {VAULT_PATH}")
    print(f"Approved: {APPROVED_PATH}")
    print("=" * 60)
    
    if args.status:
        posts = get_approved_posts()
        print(f"\n📋 Pending Posts: {len(posts)}")
        for post in posts:
            data = parse_post_file(post)
            print(f"  - {post.name} ({data['platform']})")
        return
    
    if args.dry_run:
        posts = get_approved_posts()
        print(f"\n🔍 DRY RUN - Would post {len(posts)} post(s):")
        for post in posts:
            data = parse_post_file(post)
            print(f"\n  Platform: {data['platform']}")
            print(f"  Content: {data['content'][:100]}...")
            print(f"  Hashtags: {', '.join(data['hashtags'])}")
        return
    
    # Process posts
    results = process_posts(args.platform)
    
    print("\n" + "=" * 60)
    print("✅ SOCIAL POSTING COMPLETE")
    print("=" * 60)
    print(f"Processed: {results['processed']}")
    print(f"Twitter Posts: {results['twitter_posts']}")
    print(f"Facebook Posts: {results['facebook_posts']}")
    print(f"Successful: {results['successful']}")
    print(f"Failed: {results['failed']}")
    print("=" * 60)


if __name__ == "__main__":
    main()
