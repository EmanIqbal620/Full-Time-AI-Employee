from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
import os

from base_watcher import BaseWatcher

load_dotenv()

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

class GmailWatcher(BaseWatcher):
    def __init__(self, vault_path: str, credentials_path: str):
        super().__init__(vault_path, check_interval=120)
        self.credentials_path = credentials_path
        self.token_path = Path(credentials_path).parent / "token.json"
        self.service = self._authenticate()
        self.processed_ids = set()

    def _authenticate(self):
        creds = None
        if self.token_path.exists():
            creds = Credentials.from_authorized_user_file(str(self.token_path), SCOPES)
        if not creds or not creds.valid:
            flow = InstalledAppFlow.from_client_secrets_file(self.credentials_path, SCOPES)
            creds = flow.run_local_server(port=0)
            self.token_path.write_text(creds.to_json())
        return build("gmail", "v1", credentials=creds)

    def check_for_updates(self) -> list:
        results = self.service.users().messages().list(
            userId="me", q="is:unread is:important"
        ).execute()
        messages = results.get("messages", [])
        return [m for m in messages if m["id"] not in self.processed_ids]

    def create_action_file(self, message) -> Path:
        msg = self.service.users().messages().get(
            userId="me", id=message["id"]
        ).execute()
        headers = {h["name"]: h["value"] for h in msg["payload"]["headers"]}
        subject = headers.get("Subject", "No Subject")
        sender = headers.get("From", "Unknown")
        snippet = msg.get("snippet", "")
        keywords = ["urgent", "asap", "invoice", "payment", "help"]
        priority = "high" if any(k in snippet.lower() or k in subject.lower() for k in keywords) else "normal"
        content = f"""---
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
- [ ] Review email
- [ ] Reply to sender
- [ ] Archive after processing
"""
        filepath = self.needs_action / f"EMAIL_{message['id']}.md"
        filepath.write_text(content)
        self.processed_ids.add(message["id"])
        self.logger.info(f"Created: {filepath.name}")
        return filepath

if __name__ == "__main__":
    watcher = GmailWatcher(
        vault_path=os.getenv("VAULT_PATH"),
        credentials_path=os.getenv("GMAIL_CREDENTIALS_PATH")
    )
    watcher.run()
