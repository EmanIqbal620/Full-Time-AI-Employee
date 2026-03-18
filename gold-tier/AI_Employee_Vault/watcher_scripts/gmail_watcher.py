"""
Gmail Watcher - Fetches unread important emails from Gmail
Saves them to Needs_Action/ folder for processing
"""

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
import time, logging, os

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
VAULT_PATH = Path(os.getenv("VAULT_PATH", ""))
CREDS_PATH = os.getenv("GMAIL_CREDENTIALS_PATH", "")
CHECK_INTERVAL = 120  # seconds
KEYWORDS = ["urgent", "asap", "invoice", "payment", "important"]

def authenticate():
    """Authenticate with Gmail API using OAuth2."""
    token = Path(CREDS_PATH).parent / "token.json"
    creds = None
    if token.exists():
        creds = Credentials.from_authorized_user_file(str(token), SCOPES)
    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(CREDS_PATH, SCOPES)
        creds = flow.run_local_server(port=0)
        token.write_text(creds.to_json())
    return build("gmail", "v1", credentials=creds)

def fetch_emails(service):
    """Fetch unread important emails from Gmail."""
    res = service.users().messages().list(userId="me", q="is:unread is:important").execute()
    return res.get("messages", [])

def save_email(service, msg_id, processed):
    """Save email to Needs_Action/ folder."""
    if msg_id in processed:
        return
    
    msg = service.users().messages().get(userId="me", id=msg_id).execute()
    headers = {h["name"]: h["value"] for h in msg["payload"]["headers"]}
    subject = headers.get("Subject", "No Subject")
    sender = headers.get("From", "Unknown")
    snippet = msg.get("snippet", "")
    
    priority = "high" if any(k in (snippet+subject).lower() for k in KEYWORDS) else "normal"
    
    folder = VAULT_PATH / "Needs_Action"
    folder.mkdir(exist_ok=True)
    fp = folder / f"EMAIL_{msg_id}.md"
    
    fp.write_text(f"""---
type: email
from: {sender}
subject: {subject}
received: {datetime.now().isoformat()}
priority: {priority}
status: pending
---

## Email Content
{snippet}

## Suggested Actions
- [ ] Triage using triage-email skill
- [ ] Create plan using create-plan skill
- [ ] Draft reply using draft-reply skill
- [ ] Get approval before sending reply
""")
    
    processed.add(msg_id)
    logger.info(f"Saved EMAIL_{msg_id}.md | Priority: {priority}")

def main():
    """Main watcher loop."""
    logger.info("Gmail Watcher starting...")
    service = authenticate()
    processed = set()
    
    while True:
        try:
            emails = fetch_emails(service)
            logger.info(f"Found {len(emails)} unread important emails")
            for e in emails:
                save_email(service, e["id"], processed)
        except Exception as e:
            logger.error(f"Error: {e}")
        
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
            pidfile = Path(__file__).parent / ".pids" / "gmail.pid"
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
