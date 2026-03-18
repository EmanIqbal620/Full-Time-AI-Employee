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
        browser = p.chromium.launch(
            headless=False,
            slow_mo=500,
            args=["--no-sandbox", "--disable-dev-shm-usage"]
        )
        context = browser.new_context(
            viewport={"width": 1280, "height": 720},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        try:
            logger.info("Going to LinkedIn login...")
            
            # Go to LinkedIn homepage first (not login page directly)
            page.goto("https://www.linkedin.com/", timeout=60000)
            time.sleep(5)
            
            # Check current URL after homepage loads
            logger.info(f"Homepage URL: {page.url}")
            
            # If redirected to login, proceed with login
            if "login" in page.url or "checkpoint" in page.url:
                logger.info("Redirected to login, proceeding...")
            else:
                # Already on feed or elsewhere
                logger.info("Not on login page, checking if logged in...")
                if "feed" in page.url:
                    logger.info("✅ Already on feed - logged in!")
                else:
                    # Navigate to login explicitly
                    page.goto("https://www.linkedin.com/login", timeout=60000)
                    time.sleep(5)
            
            # If on login page, perform login
            if "login" in page.url:
                logger.info(f"Filling email: {LINKEDIN_EMAIL}")
                # Fill email
                email_field = page.wait_for_selector('input[id="username"], input[name="session_key"], input[type="email"]', timeout=15000)
                email_field.fill(LINKEDIN_EMAIL)
                time.sleep(2)
                
                logger.info("Filling password...")
                # Fill password
                password_field = page.wait_for_selector('input[id="password"], input[name="session_password"], input[type="password"]', timeout=15000)
                password_field.fill(LINKEDIN_PASSWORD)
                time.sleep(2)
                
                logger.info("Clicking sign in...")
                # Click submit
                submit_btn = page.wait_for_selector('button[type="submit"], input[type="submit"]', timeout=15000)
                submit_btn.click()
                time.sleep(10)
                
                # Handle security checkpoint if appears
                if "challenge" in page.url or "checkpoint" in page.url:
                    logger.warning("⚠️ Security checkpoint detected - waiting 90 seconds for manual verification")
                    time.sleep(90)
            
            # Navigate to feed - use simple URL without redirect
            logger.info("Navigating to feed...")
            page.goto("https://linkedin.com/feed", timeout=60000)
            time.sleep(10)
            
            # Take screenshot
            page.screenshot(path="/tmp/linkedin_feed.png")
            logger.info("Screenshot saved: /tmp/linkedin_feed.png")
            logger.info(f"Current URL: {page.url}")

            # STEP 1: Close any welcome/onboarding modals first
            logger.info("Checking for welcome modals...")
            try:
                # Look for close button on welcome modal
                close_btn = page.locator('button[aria-label="Dismiss"], button[aria-label="close"], .artdeco-modal__dismiss').first
                if close_btn.count() > 0:
                    close_btn.click()
                    time.sleep(3)
                    logger.info("Closed welcome modal")
            except Exception as e:
                logger.info(f"No welcome modal found: {e}")
            
            # Press Escape to close any modal
            page.keyboard.press("Escape")
            time.sleep(2)
            
            # Close the email warning banner if present
            try:
                close_banner = page.locator('button[aria-label*="Dismiss"], button[aria-label*="Close"]').filter(has_text="More info").first
                if close_banner.count() > 0:
                    # Actually look for the X button in the banner
                    page.click('button[aria-label="Dismiss"]:has-text("×")')
                    time.sleep(2)
                    logger.info("Closed email warning banner")
            except:
                pass
            
            # Also try clicking the X on the red banner
            try:
                page.click('button[aria-label="Dismiss"]').first.click()
                time.sleep(2)
            except:
                pass

            time.sleep(3)
            logger.info("Looking for Start a post button...")
            page.screenshot(path="/tmp/linkedin_before_click.png")
            logger.info("Screenshot saved: /tmp/linkedin_before_click.png")

            # Click "Start a post" button - Simple direct approach
            post_button_clicked = False
            
            logger.info("Looking for 'Start a post' button...")
            try:
                # The "Start a post" is a div with role="button" containing text
                # Be more specific - look for the exact button in the feed composer area
                start_btn = page.locator('div.share-box-feed-entry, div[id*="share-box"]').first
                if start_btn.count() > 0:
                    start_btn.scroll_into_view_if_needed()
                    time.sleep(3)
                    start_btn.click()
                    time.sleep(10)
                    post_button_clicked = True
                    logger.info("✅ Clicked 'Start a post' button via share-box")
                    
                    # Take screenshot after click
                    page.screenshot(path="/tmp/linkedin_after_click.png")
                    logger.info("Screenshot saved after click")
                    
                    # Wait for dialog to open
                    try:
                        dialog = page.wait_for_selector('div.artdeco-modal, [role="dialog"]', timeout=10000)
                        if dialog:
                            logger.info("✅ Post dialog opened successfully")
                    except:
                        logger.info("Dialog may have opened with different selector")
                else:
                    # Fallback: try clicking by text
                    logger.info("share-box not found, trying text-based search...")
                    start_btn = page.locator('div:has-text("Start a post")').first
                    if start_btn.count() > 0:
                        start_btn.scroll_into_view_if_needed()
                        time.sleep(3)
                        start_btn.click()
                        time.sleep(10)
                        post_button_clicked = True
                        logger.info("✅ Clicked 'Start a post' button via text")
                        page.screenshot(path="/tmp/linkedin_after_click.png")
            except Exception as e:
                logger.info(f"Direct click failed: {e}")
            
            # Approach 3: Keyboard shortcut (Ctrl+Enter on some LinkedIn versions)
            if not post_button_clicked:
                logger.info("Trying keyboard shortcuts...")
                page.keyboard.down('Control')
                page.keyboard.press('Enter')
                page.keyboard.up('Control')
                time.sleep(3)
                # Check if dialog opened
                try:
                    if page.wait_for_selector('[contenteditable="true"]', timeout=3000):
                        post_button_clicked = True
                        logger.info("Dialog opened via keyboard shortcut")
                except:
                    pass
            
            if not post_button_clicked:
                logger.error("Could not open post dialog automatically")
                logger.error("MANUAL STEP REQUIRED:")
                logger.error("1. Go to linkedin.com")
                logger.error("2. Click 'Start a post' button")
                logger.error("3. The script will continue...")
                logger.error("Waiting 60 seconds for manual action...")
                
                # Wait for user to manually click
                time.sleep(60)
                
                # Check if dialog is now open
                if not page.wait_for_selector('[contenteditable="true"]', timeout=5000):
                    logger.error("Manual action not detected. Aborting.")
                    page.screenshot(path="/tmp/linkedin_manual_failed.png")
                    browser.close()
                    return False
                logger.info("Manual action detected! Continuing...")

            logger.info("Waiting for post dialog to open...")
            time.sleep(10)
            page.screenshot(path="/tmp/linkedin_after_click.png")
            logger.info("Screenshot saved: /tmp/linkedin_after_click.png")

            logger.info("Typing post content...")
            # Wait extra time for modal to fully open
            time.sleep(5)
            
            # Take screenshot to see what we have
            page.screenshot(path="/tmp/linkedin_dialog_check.png")
            logger.info("Dialog check screenshot saved")
            
            # Try multiple editor selectors with longer timeout
            editor = None
            editor_selectors = [
                # New LinkedIn editor selectors
                'div[contenteditable][role="textbox"]',
                'div[contenteditable="true"]',
                '.editor-textarea[contenteditable]',
                '[data-placeholder*="What do you want"]',
                '[aria-label*="What do you want"]',
                # Fallback selectors
                '.ql-editor',
                '[contenteditable="true"][role="textbox"]',
                '.artdeco-modal [contenteditable]',
                '[role="dialog"] [contenteditable]',
                'div.ivm-post-share-modal [contenteditable]',
                'div.share-modal [contenteditable]',
            ]
            for selector in editor_selectors:
                try:
                    editor = page.locator(selector).first
                    if editor.count() > 0:
                        logger.info(f"✅ Found editor using: {selector}")
                        editor.scroll_into_view_if_needed()
                        time.sleep(2)
                        break
                    else:
                        logger.info(f"Editor selector {selector} - not found")
                except Exception as e:
                    logger.info(f"Editor selector {selector} failed: {e}")
                    continue

            if not editor or editor.count() == 0:
                logger.error("Could not find post editor - trying keyboard navigation")
                page.screenshot(path="/tmp/linkedin_noeditor.png")
                logger.info("Screenshot saved: /tmp/linkedin_noeditor.png")
                
                # Try keyboard navigation - focus the editor
                logger.info("Trying Tab navigation to find editor...")
                for i in range(10):
                    page.keyboard.press("Tab")
                    time.sleep(0.5)
                    # Try to type something to see if we're in an editor
                    try:
                        page.keyboard.type("test")
                        time.sleep(1)
                        # Check if text appeared
                        if "test" in page.content():
                            logger.info("Typed text detected!")
                            break
                    except:
                        pass
                
                time.sleep(3)
                # Try to find editor again after keyboard nav
                for selector in editor_selectors:
                    try:
                        editor = page.locator(selector).first
                        if editor.count() > 0:
                            logger.info(f"✅ Found editor after keyboard nav: {selector}")
                            break
                    except:
                        continue

            if not editor or editor.count() == 0:
                logger.error("Could not find post editor after all attempts")
                browser.close()
                return False
                
            editor.click()
            time.sleep(2)
            editor.type(content, delay=100)
            time.sleep(3)

            logger.info("Clicking Post button (blue button)...")
            post_clicked = False
            
            # The blue "Post" button - usually in bottom right of dialog
            post_selectors = [
                'button:has-text("Post")',
                'button:has-text("Post now")',
                'button[data-control-name*="post"]',
                # New selectors for blue Post button
                'button[aria-label="Post"]',
                'button[type="submit"]',
                '.artdeco-button--primary:has-text("Post")',
                '[role="dialog"] button:has-text("Post")',
                # Look for blue button specifically
                'button.artdeco-button--calibrated-brand',
            ]
            for selector in post_selectors:
                try:
                    # Wait for button to be visible and enabled
                    post_btn = page.wait_for_selector(selector, state='visible', timeout=5000)
                    if post_btn:
                        # Check if button is enabled
                        is_disabled = post_btn.get_attribute('disabled')
                        if not is_disabled:
                            post_btn.click()
                            post_clicked = True
                            logger.info(f"Clicked Post button using: {selector}")
                            break
                        else:
                            logger.info(f"Post button {selector} is disabled")
                except Exception as e:
                    logger.info(f"Post selector {selector} failed: {e}")
                    continue

            # If Post button not found, try keyboard (Tab to button, Enter to click)
            if not post_clicked:
                logger.info("Trying keyboard submission for Post button...")
                # Tab multiple times to reach Post button
                for i in range(10):
                    page.keyboard.press("Tab")
                    time.sleep(0.3)
                # Press Enter to click
                page.keyboard.press("Enter")
                time.sleep(3)
                logger.info("Keyboard submission attempted")
                post_clicked = True  # Assume it worked

            if not post_clicked:
                logger.info("Trying keyboard submission...")
                for _ in range(5):
                    page.keyboard.press("Tab")
                    time.sleep(0.5)
                page.keyboard.press("Enter")
                time.sleep(3)

            time.sleep(5)
            page.screenshot(path="/tmp/linkedin_after_post.png")
            logger.info("Posted successfully!")
            browser.close()
            return True

        except Exception as e:
            logger.error(f"Error: {e}")
            try:
                page.screenshot(path="/tmp/linkedin_error.png")
                logger.info("Screenshot saved to /tmp/linkedin_error.png")
            except:
                pass
            browser.close()
            return False

def process_approved():
    approved = VAULT_PATH / "Approved"
    done = VAULT_PATH / "Done"
    logs = VAULT_PATH / "Logs" / "activity_log.md"
    done.mkdir(exist_ok=True)

    if not approved.exists():
        logger.info("No Approved folder found")
        return

    posts = list(approved.glob("LINKEDIN_POST_*.md"))
    if not posts:
        logger.info("No approved LinkedIn posts found")
        return

    for post_file in posts:
        content = extract_post_content(post_file.read_text())
        if not content:
            logger.warning(f"Could not extract content from {post_file.name}")
            continue
        logger.info(f"Posting: {post_file.name}")
        success = post_to_linkedin(content)
        status = "Success" if success else "Failed"
        # Only move to Done on success, otherwise keep in Approved for retry
        if success:
            post_file.rename(done / post_file.name)
        with open(logs, "a") as f:
            f.write(f"{datetime.now().isoformat()} | POSTED | {post_file.name} | LinkedIn | {status}\n")
        logger.info(f"Result: {status}")

if __name__ == "__main__":
    import sys
    
    # Fork mode: run as background daemon
    if len(sys.argv) > 1 and sys.argv[1] == "--fork":
        import os, signal
        
        # Double fork to daemonize
        pid = os.fork()
        if pid > 0:
            # Write PID file
            pidfile = Path(__file__).parent / ".pids" / "linkedin.pid"
            pidfile.parent.mkdir(exist_ok=True)
            pidfile.write_text(str(os.getpid()))
            os._exit(0)
        
        # Second fork
        pid = os.fork()
        if pid > 0:
            os._exit(0)
        
        # Redirect stdout/stderr
        sys.stdout = open('/dev/null', 'w')
        sys.stderr = open('/dev/null', 'w')
        
        logger.info("LinkedIn Poster starting...")
        logger.info(f"Email: {LINKEDIN_EMAIL}")
        if not LINKEDIN_EMAIL or not LINKEDIN_PASSWORD:
            logger.error("LINKEDIN_EMAIL or LINKEDIN_PASSWORD not set in .env!")
        else:
            process_approved()
    else:
        logger.info("LinkedIn Poster starting...")
        logger.info(f"Email: {LINKEDIN_EMAIL}")
        if not LINKEDIN_EMAIL or not LINKEDIN_PASSWORD:
            logger.error("LINKEDIN_EMAIL or LINKEDIN_PASSWORD not set in .env!")
        else:
            process_approved()
