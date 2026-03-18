# 🤖 AI Employee Vault - Gold Tier

> Autonomous business operations agent with social media, accounting, and executive briefing capabilities.

---

## 📋 Table of Contents

- [Quick Start](#quick-start)
- [Features](#features)
- [Architecture](#architecture)
- [Setup Guide](#setup-guide)
- [Watcher Scripts](#watcher-scripts)
- [Skills Library](#skills-library)
- [MCP Integration](#mcp-integration)
- [API Configuration](#api-configuration)
- [Troubleshooting](#troubleshooting)

---

## 🚀 Quick Start

### 1. Clone & Install

```bash
cd /mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault

# Install Python dependencies
cd watcher_scripts
pip install -r requirements.txt

# Install Odoo MCP (Node.js required)
cd ../mcp-servers/odoo-mcp
npm install
```

### 2. Configure Environment

Create `.env` file in project root:

```bash
# Odoo Configuration
ODOO_URL=https://your-company.odoo.com
ODOO_DB=your_database
ODOO_USER=your_email@company.com
ODOO_PASS=your_api_key

# Twitter API
TWITTER_API_KEY=your_key
TWITTER_API_SECRET=your_secret
TWITTER_ACCESS_TOKEN=your_token
TWITTER_ACCESS_SECRET=your_secret

# Facebook API
FACEBOOK_PAGE_ID=your_page_id
FACEBOOK_ACCESS_TOKEN=your_token
```

### 3. Start Watchers

```bash
# Start all watchers
bash watcher_scripts/start_all.sh

# Or start individually
python watcher_scripts/ralph_loop.py &
python watcher_scripts/watchdog.py &
```

### 4. Verify Setup

```bash
# Check watcher status
python watcher_scripts/watchdog.py --status

# Check pending posts
python watcher_scripts/social_poster.py --status
```

---

## ✨ Features

### 🔄 Ralph Loop
Autonomous agent that continuously processes pending items:
- Reads Needs_Action/ folder
- Creates plans and drafts replies
- Moves completed items to Done/
- Maximum 10 iterations per session

### 📊 CEO Briefing
Automated executive summaries:
- Generates Monday morning briefings
- Analyzes business metrics
- Tracks pending decisions
- Financial snapshots

### 🐕 Watchdog
Process monitoring and auto-restart:
- Monitors filesystem_watcher.py
- Monitors gmail_watcher.py
- Automatic restart on crash
- Restart logging

### 🔍 Audit Logger
Compliance and reporting:
- Converts activity logs to JSON
- Detects anomalies
- Generates audit reports
- Scheduled audits

### 📱 Social Poster
Multi-platform posting:
- Twitter/X integration
- Facebook page posting
- Approved content only
- Auto-moves to Done/

### 🧾 Odoo MCP
Accounting integration:
- Create invoices
- Track revenue
- Manage customers
- Register payments

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     AI Employee Vault                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐            │
│  │   Ralph     │  │    CEO      │  │  Watchdog   │            │
│  │   Loop      │  │  Briefing   │  │  Monitor    │            │
│  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘            │
│         │                │                │                     │
│         └────────────────┼────────────────┘                     │
│                          │                                      │
│              ┌───────────▼───────────┐                         │
│              │   Skills Framework    │                         │
│              └───────────┬───────────┘                         │
│                          │                                      │
│     ┌────────────────────┼────────────────────┐               │
│     │                    │                    │               │
│     ▼                    ▼                    ▼               │
│ ┌─────────┐      ┌─────────────┐      ┌─────────────┐        │
│ │  Odoo   │      │   Social    │      │   Audit     │        │
│ │   MCP   │      │   Poster    │      │   Logger    │        │
│ └────┬────┘      └──────┬──────┘      └──────┬──────┘        │
│      │                  │                    │                │
└──────┼──────────────────┼────────────────────┼────────────────┘
       │                  │                    │
       ▼                  ▼                    ▼
  ┌─────────┐      ┌─────────────┐      ┌─────────────┐
  │  Odoo   │      │ Twitter/    │      │   Logs/     │
  │  JSON   │      │ Facebook    │      │   audit/    │
  │  RPC    │      │   APIs      │      │             │
  └─────────┘      └─────────────┘      └─────────────┘
```

---

## 📁 Directory Structure

```
AI_Employee_Vault/
├── watcher_scripts/
│   ├── ralph_loop.py        # Autonomous processor
│   ├── ceo_briefing.py      # Executive briefings
│   ├── watchdog.py          # Process monitor
│   ├── audit_logger.py      # Audit generator
│   └── social_poster.py     # Social media poster
├── mcp-servers/
│   └── odoo-mcp/
│       ├── index.js         # Odoo MCP server
│       └── package.json
├── skills/
│   ├── ceo-briefing/
│   ├── post-facebook/
│   ├── post-twitter/
│   ├── odoo-invoice/
│   ├── ralph-loop/
│   ├── error-recovery/
│   └── audit-log/
├── Briefings/
├── Accounting/
├── Plans/
├── Logs/
│   └── audit/
├── Approved/
├── Done/
├── Needs_Action/
├── Pending_Approval/
├── README.md
├── ARCHITECTURE.md
└── Dashboard.md
```

---

## 🛠️ Setup Guide

### Prerequisites

- Python 3.8+
- Node.js 18+
- Odoo account (optional)
- Twitter Developer account (optional)
- Facebook Developer account (optional)

### Python Dependencies

Create `watcher_scripts/requirements.txt`:

```
tweepy>=4.14.0
requests>=2.31.0
```

Install:
```bash
pip install -r watcher_scripts/requirements.txt
```

### Node.js Dependencies

```bash
cd mcp-servers/odoo-mcp
npm install
```

### MCP Configuration

Add to your MCP client config:

```json
{
  "mcpServers": {
    "odoo": {
      "command": "node",
      "args": ["/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault/mcp-servers/odoo-mcp/index.js"],
      "env": {
        "ODOO_URL": "https://your-company.odoo.com",
        "ODOO_DB": "your_db",
        "ODOO_USER": "your_user",
        "ODOO_PASS": "your_pass"
      }
    }
  }
}
```

---

## 🔧 Watcher Scripts

### Ralph Loop

```bash
# Run once
python watcher_scripts/ralph_loop.py

# Run with options
python watcher_scripts/ralph_loop.py --max-iterations 20
```

### CEO Briefing

```bash
# Generate briefing
python watcher_scripts/ceo_briefing.py

# Generates Briefings/YYYYMMDD_Monday_Briefing.md
```

### Watchdog

```bash
# Start monitoring
python watcher_scripts/watchdog.py

# Check status
python watcher_scripts/watchdog.py --status

# Start all processes
python watcher_scripts/watchdog.py --start

# Stop all processes
python watcher_scripts/watchdog.py --stop
```

### Audit Logger

```bash
# Generate audit report
python watcher_scripts/audit_logger.py

# Output: Logs/audit/YYYYMMDD_audit.json
```

### Social Poster

```bash
# Post to all platforms
python watcher_scripts/social_poster.py

# Post to Twitter only
python watcher_scripts/social_poster.py --platform twitter

# Dry run (preview)
python watcher_scripts/social_poster.py --dry-run

# Check pending posts
python watcher_scripts/social_poster.py --status
```

---

## 📚 Skills Library

See [SKILLS_LIBRARY.md](SKILLS_LIBRARY.md) for complete documentation.

| Skill | Command | Description |
|-------|---------|-------------|
| ceo-briefing | `skills/ceo-briefing/SKILL.md` | Executive summaries |
| post-facebook | `skills/post-facebook/SKILL.md` | Facebook posts |
| post-twitter | `skills/post-twitter/SKILL.md` | Twitter/X posts |
| odoo-invoice | `skills/odoo-invoice/SKILL.md` | Odoo Accounting |
| ralph-loop | `skills/ralph-loop/SKILL.md` | Autonomous loop |
| error-recovery | `skills/error-recovery/SKILL.md` | Error handling |
| audit-log | `skills/audit-log/SKILL.md` | Audit reports |

---

## 🔌 MCP Integration

### Odoo MCP Tools

| Tool | Description |
|------|-------------|
| `create_invoice` | Create new invoice |
| `list_invoices` | List invoices with filters |
| `get_invoice` | Get specific invoice |
| `get_revenue` | Revenue statistics |
| `create_customer` | Create new customer |
| `validate_invoice` | Post draft invoice |
| `register_payment` | Record payment |

### Example Usage

```python
# Via MCP client
result = mcp.call_tool("odoo", "create_invoice", {
    "partner_name": "Acme Corp",
    "lines": [
        {"name": "Consulting", "quantity": 10, "price_unit": 150}
    ]
})
```

---

## 🔑 API Configuration

### Twitter API

1. Go to https://developer.twitter.com
2. Create a project and app
3. Generate API keys
4. Set environment variables:

```bash
export TWITTER_API_KEY=your_key
export TWITTER_API_SECRET=your_secret
export TWITTER_ACCESS_TOKEN=your_token
export TWITTER_ACCESS_SECRET=your_secret
```

### Facebook API

1. Go to https://developers.facebook.com
2. Create an app
3. Get Page ID and Access Token
4. Set environment variables:

```bash
export FACEBOOK_PAGE_ID=your_page_id
export FACEBOOK_ACCESS_TOKEN=your_token
```

### Odoo API

1. Enable Developer Mode in Odoo
2. Go to Settings → Users → Your User
3. Generate API Key
4. Set environment variables:

```bash
export ODOO_URL=https://your-company.odoo.com
export ODOO_DB=your_database
export ODOO_USER=your_email
export ODOO_PASS=your_api_key
```

---

## 🐛 Troubleshooting

### Watchers Not Starting

```bash
# Check Python version
python --version  # Should be 3.8+

# Check dependencies
pip list | grep -E "tweepy|requests"

# Run with verbose output
python watcher_scripts/watchdog.py --status
```

### MCP Connection Failed

```bash
# Test Odoo connection
curl -X POST https://your-odoo.com/web/session/authenticate \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"call","params":{"db":"your_db","login":"user","password":"pass"},"id":1}'
```

### Social Posting Fails

```bash
# Verify credentials
echo $TWITTER_API_KEY
echo $FACEBOOK_ACCESS_TOKEN

# Test with dry run
python watcher_scripts/social_poster.py --dry-run
```

### Audit Not Generating

```bash
# Check activity log exists
cat Logs/activity_log.md

# Check permissions
ls -la Logs/
```

---

## 📞 Support

- Documentation: See `SKILLS_LIBRARY.md` and `ARCHITECTURE.md`
- Logs: Check `Logs/activity_log.md` and `Logs/watchdog.log`
- Status: Run `python watcher_scripts/watchdog.py --status`

---

<div align="center">

**AI Employee Vault - Gold Tier** | v0.2

Built for autonomous business operations

</div>
