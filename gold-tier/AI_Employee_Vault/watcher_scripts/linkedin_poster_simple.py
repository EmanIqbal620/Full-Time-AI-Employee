from playwright.sync_api import sync_playwright
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
import os, logging, time

load_dotenv(dotenv_path=str(Path(__file__).parent / ".env"))
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

LINKEDIN_EMAIL = os.getenv("LINKEDIN_EMAIL", "")
LINKEDIN_PASSWORD = os.getenv("LINKEDIN_PASSWORD", "")
VAULT_PATH = Path(os.getenv("VAULT_PATH", ""))

def extract_post_content(content):
    start = content.find("# LinkedIn Post Draft\n")
    if start == -1:
        return None
    start += len("# LinkedIn Post Draft\n")
    end = content.find("\n---\nMove to Approved")
    return content[start:end if end != -1 else len(content)].strip()

def post_to_linkedin(content):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()
        try:
            # Go to LinkedIn
            logger.info("Going to LinkedIn...")
            page.goto("https://www.linkedin.com/", timeout=60000)
            time.sleep(5)
            
            # Login if needed
            if "login" in page.url:
                logger.info("Login page detected")
                page.fill("#username", LINKEDIN_EMAIL)
                time.sleep(1)
                page.fill("#password", LINKEDIN_PASSWORD)
                time.sleep(1)
                page.click('[type="submit"]')
                time.sleep(10)
            
            # Go to feed
            page.goto("https://www.linkedin.com/feed/", timeout=30000)
            time.sleep(5)
            
            # Click "Start a post"
            logger.info("Clicking Start a post...")
            page.click('button:has-text("Start a post")', timeout=10000)
            time.sleep(5)
            
            # Type content
            logger.info("Typing content...")
            editor = page.wait_for_selector('.ql-editor', timeout=10000)
            editor.type(content, delay=50)
            time.sleep(3)
            
            # Click Post button
            logger.info("Clicking Post button...")
            page.click('button:has-text("Post")', timeout=10000)
            time.sleep(5)
            
            logger.info("Posted successfully!")
            browser.close()
            return True
        except Exception as e:
            logger.error(f"Error: {e}")
            browser.close()
            return False

def process_approved():
    approved = VAULT_PATH / "Approved"
    done = VAULT_PATH / "Done"
    logs = VAULT_PATH / "Logs" / "activity_log.md"
    done.mkdir(exist_ok=True)

    if not approved.exists():
        return

    posts = list(approved.glob("LINKEDIN_POST_*.md"))
    for post_file in posts:
        content = extract_post_content(post_file.read_text())
        if not content:
            logger.warning(f"Could not extract content from {post_file.name}")
            continue
        logger.info(f"Posting: {post_file.name}")
        success = post_to_linkedin(content)
        status = "Success" if success else "Failed"
        if success:
            post_file.rename(done / post_file.name)
        with open(logs, "a") as f:
            f.write(f"{datetime.now().isoformat()} | POSTED | {post_file.name} | LinkedIn | {status}\n")
        logger.info(f"Result: {status}")

if __name__ == "__main__":
    logger.info("LinkedIn Poster starting...")
    logger.info(f"Email: {LINKEDIN_EMAIL}")
    if not LINKEDIN_EMAIL or not LINKEDIN_PASSWORD:
        logger.error("LINKEDIN_EMAIL or LINKEDIN_PASSWORD not set!")
    else:
        process_approved()
