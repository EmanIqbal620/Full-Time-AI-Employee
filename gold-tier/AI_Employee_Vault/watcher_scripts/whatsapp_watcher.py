"""
WhatsApp Watcher - Monitors WhatsApp Web for new messages
Saves urgent messages to Needs_Action/ folder for processing
"""

from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
import time, logging, os

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("❌ playwright not installed. Run: pip install playwright")
    print("Then run: playwright install chromium")
    exit(1)

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

VAULT_PATH = Path(os.getenv("VAULT_PATH", Path.home() / "AI_Employee_Vault"))
SESSION_PATH = Path(__file__).parent / "whatsapp_session"
CHECK_INTERVAL = 30  # seconds

def scan_whatsapp():
    """Scan WhatsApp Web for new unread messages."""
    found = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(
                storage_state=SESSION_PATH / "storage.json" if SESSION_PATH.exists() else None
            )
            page = context.new_page()
            page.goto("https://web.whatsapp.com", timeout=60000)
            
            # Wait for chat list to load
            page.wait_for_selector('div[role="row"]', timeout=10000)
            
            # Find unread messages (look for unread badge)
            unread_chats = page.query_selector_all('span[aria-label*="unread"]')
            
            for chat in unread_chats[:5]:  # Max 5 chats
                try:
                    # Get chat name
                    chat_name = chat.query_selector('span[title]')
                    name = chat_name.get_attribute('title') if chat_name else "Unknown"
                    
                    # Get last message preview
                    msg_preview = chat.query_selector('span[aria-label]')
                    if msg_preview:
                        text = msg_preview.get_attribute('aria-label')
                        
                        # Check for urgent keywords
                        urgent_keywords = ['urgent', 'asap', 'emergency', 'help', 'invoice', 'payment']
                        if any(k in text.lower() for k in urgent_keywords):
                            found.append(f"From: {name} - {text}")
                            logger.info(f"Urgent WhatsApp found: {text[:50]}")
                except Exception as e:
                    logger.error(f"Error processing chat: {e}")
            
            ctx = browser.new_context()
            ctx.close()
            browser.close()
    except Exception as e:
        logger.error(f"WhatsApp scan error: {e}")
    
    return found

def save_to_vault(message_text):
    """Save WhatsApp message to Needs_Action/ folder."""
    folder = VAULT_PATH / "Needs_Action"
    folder.mkdir(exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = folder / f"WHATSAPP_{ts}.md"
    
    filepath.write_text(f"""---
type: whatsapp
received: {datetime.now().isoformat()}
priority: high
status: pending
---

## WhatsApp Message Content
{message_text}

## Suggested Actions
- [ ] Triage this message using triage-email skill
- [ ] Create plan using create-plan skill
- [ ] Draft reply using draft-reply skill
- [ ] Get approval before replying
""")
    
    logger.info(f"Saved: {filepath.name}")

def main():
    """Main watcher loop."""
    logger.info("WhatsApp Watcher starting...")
    logger.info(f"Session: {SESSION_PATH}")
    logger.info("NOTE: First run opens browser - scan QR code with phone")
    
    while True:
        try:
            messages = scan_whatsapp()
            for msg in messages:
                save_to_vault(msg)
        except Exception as e:
            logger.error(f"Error: {e}")
        
        logger.info(f"Sleeping {CHECK_INTERVAL}s...")
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    import sys
    
    # Fork mode: run as background daemon
    if len(sys.argv) > 1 and sys.argv[1] == "--fork":
        import os, signal
        
        # Double fork to daemonize
        pid = os.fork()
        if pid > 0:
            # Write PID file
            pidfile = Path(__file__).parent / ".pids" / "whatsapp.pid"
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
        
        main()
    else:
        main()
