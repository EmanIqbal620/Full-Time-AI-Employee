#!/usr/bin/env python3
"""
Facebook Post Helper

Posts approved Facebook posts using the Facebook MCP server.
Reads from Approved/ folder and moves posted files to Done/.
"""

import os
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

# Configuration
VAULT_PATH = Path("/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault")
APPROVED_PATH = VAULT_PATH / "Approved"
DONE_PATH = VAULT_PATH / "Done"
LOGS_PATH = VAULT_PATH / "Logs"
FACEBOOK_MCP_PATH = VAULT_PATH / "mcp-servers" / "facebook-mcp"


def check_credentials():
    """Check if Facebook credentials are configured"""
    page_id = os.environ.get("FACEBOOK_PAGE_ID", "")
    access_token = os.environ.get("FACEBOOK_ACCESS_TOKEN", "")
    
    if not page_id or not access_token:
        # Try to load from .env file
        env_file = VAULT_PATH / ".env"
        if env_file.exists():
            content = env_file.read_text()
            for line in content.strip().split('\n'):
                if line.startswith("FACEBOOK_PAGE_ID="):
                    page_id = line.split("=", 1)[1].strip()
                elif line.startswith("FACEBOOK_ACCESS_TOKEN="):
                    access_token = line.split("=", 1)[1].strip()
    
    return bool(page_id and access_token), page_id, access_token


def parse_facebook_post(filepath: Path) -> dict:
    """Parse Facebook post file and extract content"""
    content = filepath.read_text()
    
    post_data = {
        "filepath": filepath,
        "filename": filepath.name,
        "message": "",
        "hashtags": [],
        "link": None,
        "photo_url": None,
    }
    
    # Parse frontmatter
    frontmatter_match = re.search(r'---\n(.*?)\n---', content, re.DOTALL)
    if frontmatter_match:
        frontmatter = frontmatter_match.group(1)
        
        # Check platform
        platform_match = re.search(r'platform:\s*(\w+)', frontmatter)
        if platform_match and platform_match.group(1) != "facebook":
            post_data["wrong_platform"] = platform_match.group(1)
    
    # Extract post content (after frontmatter)
    content_match = re.search(r'---\n.*?\n---\n(.*?)$', content, re.DOTALL)
    if content_match:
        post_content = content_match.group(1).strip()
        
        # Remove "Move to Approved/ to publish" type messages
        post_content = re.sub(r'\n---.*', '', post_content, flags=re.DOTALL)
        post_content = re.sub(r'Move to.*to publish.*', '', post_content, flags=re.IGNORECASE)
        
        post_data["message"] = post_content.strip()
        
        # Extract hashtags
        hashtags = re.findall(r'#(\w+)', post_content)
        post_data["hashtags"] = hashtags
        
        # Extract link if present
        link_match = re.search(r'(https?://\S+)', post_content)
        if link_match:
            post_data["link"] = link_match.group(1)
    
    return post_data


def post_via_mcp(post_data: dict) -> dict:
    """Post to Facebook using MCP server"""
    try:
        # Start Facebook MCP server
        mcp_process = subprocess.Popen(
            ["node", str(FACEBOOK_MCP_PATH / "index.js")],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        # Prepare MCP request
        request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {
                "name": "facebook_post",
                "arguments": {
                    "message": post_data["message"],
                    "link": post_data.get("link"),
                }
            }
        }
        
        # Send request
        stdout, stderr = mcp_process.communicate(
            input=json.dumps(request),
            timeout=30
        )
        
        # Parse response
        response = json.loads(stdout)
        
        if "result" in response:
            return {
                "success": True,
                "response": response["result"],
            }
        elif "error" in response:
            return {
                "success": False,
                "error": response["error"].get("message", "Unknown error"),
            }
        else:
            return {
                "success": False,
                "error": "Unknown response format",
            }
            
    except subprocess.TimeoutExpired:
        mcp_process.kill()
        return {"success": False, "error": "MCP server timeout"}
    except Exception as e:
        return {"success": False, "error": str(e)}


def post_via_api(post_data: dict, access_token: str, page_id: str) -> dict:
    """Post to Facebook using direct API call"""
    try:
        import requests
        
        url = f"https://graph.facebook.com/v18.0/{page_id}/feed"
        
        params = {
            "message": post_data["message"],
            "access_token": access_token,
        }
        
        if post_data.get("link"):
            params["link"] = post_data["link"]
        
        response = requests.post(url, data=params, timeout=30)
        result = response.json()
        
        if response.ok and "id" in result:
            return {
                "success": True,
                "post_id": result["id"],
                "post_url": f"https://facebook.com/{result['id']}",
            }
        else:
            return {
                "success": False,
                "error": result.get("error", {}).get("message", "Unknown error"),
            }
            
    except ImportError:
        return {"success": False, "error": "requests library not installed"}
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
- **Platform:** Facebook
- **Status:** POSTED
- **Post ID:** {post_result.get('post_id', 'N/A')}
- **Post URL:** {post_result.get('post_url', 'N/A')}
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
    log_entry = f"{timestamp} | FACEBOOK_POST | {filename} | {details}\n"
    
    log_file = LOGS_PATH / "activity_log.md"
    with open(log_file, "a") as f:
        f.write(log_entry)


def get_approved_facebook_posts() -> list:
    """Get all approved Facebook post files"""
    if not APPROVED_PATH.exists():
        return []
    
    posts = []
    for file in APPROVED_PATH.iterdir():
        if file.is_file() and file.suffix == '.md':
            content = file.read_text()
            if 'platform: facebook' in content:
                posts.append(file)
    
    return sorted(posts, key=lambda f: f.stat().st_mtime)


def main():
    """Main entry point"""
    print("=" * 60)
    print("📘 FACEBOOK POST HELPER")
    print("=" * 60)
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Vault: {VAULT_PATH}")
    print("=" * 60)
    
    # Check credentials
    print("\n🔐 Checking credentials...")
    has_creds, page_id, access_token = check_credentials()
    
    if not has_creds:
        print("❌ Facebook credentials not configured!")
        print("\n📝 Setup Instructions:")
        print("1. Copy .env.example to .env:")
        print(f"   cp {VAULT_PATH}/.env.example {VAULT_PATH}/.env")
        print("\n2. Edit .env and add:")
        print("   FACEBOOK_PAGE_ID=your_page_id")
        print("   FACEBOOK_ACCESS_TOKEN=your_access_token")
        print("\n3. Get credentials from:")
        print("   https://developers.facebook.com/tools/explorer/")
        print("\nSee: mcp-servers/facebook-mcp/README.md for detailed setup")
        return
    
    print(f"✅ Credentials found (Page ID: {page_id[:8]}...)")
    
    # Get approved posts
    posts = get_approved_facebook_posts()
    
    if not posts:
        print("\n📋 No approved Facebook posts found")
        print("Move posts from Pending_Approval/ to Approved/ first")
        return
    
    print(f"\n📱 Found {len(posts)} approved Facebook post(s)")
    
    # Process each post
    for post_file in posts:
        print(f"\n{'='*60}")
        print(f"Processing: {post_file.name}")
        
        # Parse post
        post_data = parse_facebook_post(post_file)
        
        if post_data.get("wrong_platform"):
            print(f"⚠️  Skipping: Wrong platform ({post_data['wrong_platform']})")
            continue
        
        print(f"📝 Message: {post_data['message'][:100]}...")
        print(f"🏷️  Hashtags: {', '.join(post_data['hashtags'])}")
        
        # Try MCP first, then direct API
        print("\n🔄 Posting via MCP...")
        result = post_via_mcp(post_data)
        
        if not result.get("success"):
            print(f"⚠️  MCP failed: {result.get('error')}")
            print("\n🔄 Trying direct API...")
            result = post_via_api(post_data, access_token, page_id)
        
        # Handle result
        if result.get("success"):
            print(f"✅ POSTED SUCCESSFULLY!")
            print(f"📎 Post ID: {result.get('post_id', 'N/A')}")
            print(f"🔗 URL: {result.get('post_url', 'N/A')}")
            
            # Move to Done
            move_to_done(post_file, result)
            
            # Log action
            log_post_action(post_file.name, True)
        else:
            print(f"❌ POST FAILED: {result.get('error')}")
            log_post_action(post_file.name, False, result.get('error'))
    
    print("\n" + "=" * 60)
    print("✅ FACEBOOK POSTING COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
