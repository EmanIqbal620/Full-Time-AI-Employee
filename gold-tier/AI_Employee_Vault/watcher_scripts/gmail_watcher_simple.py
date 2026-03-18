#!/usr/bin/env python3
"""
Simple Gmail Watcher - IMAP Version
Fetches unread emails using Gmail App Password (no OAuth needed)
Saves them to Needs_Action/ folder for Ralph Loop processing
"""

import imaplib
import email
from email.header import decode_header
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
import time, logging, os

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# Configuration
GMAIL_USER = os.getenv("GMAIL_USER", "")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD", "")
# Force Gold Tier vault path
VAULT_PATH = Path("/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault")
CHECK_INTERVAL = 120  # seconds
KEYWORDS = ["urgent", "asap", "invoice", "payment", "important"]

def get_unread_emails():
    """Fetch unread emails from Gmail using IMAP."""
    try:
        # Connect to Gmail IMAP
        mail = imaplib.IMAP4_SSL("imap.gmail.com")
        mail.login(GMAIL_USER, GMAIL_APP_PASSWORD)
        mail.select("inbox")
        
        # Search for unread emails
        status, messages = mail.search(None, "UNSEEN")
        email_ids = messages[0].split()
        
        unread = []
        for eid in email_ids:
            status, msg = mail.fetch(eid, "(RFC822)")
            for response in msg:
                if isinstance(response, tuple):
                    msg = email.message_from_bytes(response[1])
                    subject = decode_header(msg["Subject"])[0][0]
                    if isinstance(subject, bytes):
                        subject = subject.decode()
                    sender = msg["From"]
                    body = ""
                    if msg.is_multipart():
                        for part in msg.walk():
                            if part.get_content_type() == "text/plain":
                                try:
                                    body = part.get_payload(decode=True).decode()
                                except:
                                    pass
                                break
                    else:
                        try:
                            body = msg.get_payload(decode=True).decode()
                        except:
                            pass
                    
                    unread.append({
                        "id": eid.decode(),
                        "subject": subject,
                        "sender": sender,
                        "body": body[:500]  # First 500 chars
                    })
        
        mail.close()
        mail.logout()
        return unread
    except Exception as e:
        logger.error(f"Error fetching emails: {e}")
        return []

def save_email(email_data, processed):
    """Save email to Needs_Action/ folder."""
    eid = email_data["id"]
    if eid in processed:
        return
    
    subject = email_data["subject"]
    sender = email_data["sender"]
    body = email_data["body"]
    
    priority = "high" if any(k in (body+subject).lower() for k in KEYWORDS) else "normal"
    
    folder = VAULT_PATH / "Needs_Action"
    folder.mkdir(exist_ok=True)
    fp = folder / f"EMAIL_{eid}.md"
    
    fp.write_text(f"""---
type: email
from: {sender}
subject: {subject}
received: {datetime.now().isoformat()}
priority: {priority}
status: pending
---

## Email Content

{body}

## Suggested Actions
- [ ] Triage using triage-email skill
- [ ] Create plan using create-plan skill
- [ ] Draft reply using draft-reply skill
- [ ] Get approval before sending reply
""")
    
    processed.add(eid)
    logger.info(f"✅ Saved EMAIL_{eid}.md | Subject: {subject[:50]} | Priority: {priority}")

def main():
    """Main loop."""
    logger.info("📧 Simple Gmail Watcher starting...")
    logger.info(f"   Watching: {GMAIL_USER}")
    logger.info(f"   Check interval: {CHECK_INTERVAL}s")
    logger.info(f"   Vault: {VAULT_PATH}")
    
    processed = set()
    
    # Load already processed emails from log
    log_file = VAULT_PATH / "Logs" / "gmail_processed.log"
    if log_file.exists():
        with open(log_file) as f:
            processed = set(line.strip() for line in f)
    
    while True:
        try:
            unread = get_unread_emails()
            logger.info(f"Found {len(unread)} unread email(s)")
            
            for email_data in unread:
                save_email(email_data, processed)
            
            # Save processed IDs
            with open(log_file, "w") as f:
                f.write("\n".join(processed))
            
            time.sleep(CHECK_INTERVAL)
        except KeyboardInterrupt:
            logger.info("Watcher stopped by user")
            break
        except Exception as e:
            logger.error(f"Error: {e}")
            time.sleep(10)

if __name__ == "__main__":
    main()
