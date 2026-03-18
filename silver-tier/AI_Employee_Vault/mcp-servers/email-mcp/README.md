# Email MCP Server

## Purpose
Model Context Protocol (MCP) server for email operations. Enables the AI Employee to interact with email systems through a standardized interface.

## Features
- Read emails from multiple providers
- Send/reply to emails
- Manage email folders and labels
- Search and filter emails
- Handle attachments

## Configuration

### Environment Variables
```
EMAIL_PROVIDER=gmail
EMAIL_CREDENTIALS_PATH=/path/to/credentials.json
EMAIL_REFRESH_TOKEN=/path/to/token.json
```

### Supported Providers
| Provider | Status |
|----------|--------|
| Gmail | ✅ Supported |
| Outlook | 🔄 Coming soon |
| IMAP/SMTP | 🔄 Coming soon |

## Usage

### Start the Server
```bash
python email_mcp_server.py
```

### Available Tools
| Tool | Description |
|------|-------------|
| `email_read` | Read emails from inbox |
| `email_send` | Send a new email |
| `email_reply` | Reply to an existing email |
| `email_search` | Search emails by criteria |
| `email_label` | Add/remove labels from emails |

## Integration with AI Employee
This MCP server integrates with the AI Employee workflow:
1. Gmail Watcher → Fetches new emails
2. Triage-Email Skill → Categorizes emails
3. Draft-Reply Skill → Creates responses
4. Email MCP → Sends approved replies

## Security
- OAuth 2.0 authentication
- Tokens stored securely
- No credentials in plain text
- Rate limiting enabled

---
*Part of AI Employee Silver Tier*
