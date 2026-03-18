# 🏆 AI Employee - Hackathon 0 Submission

> **Complete Multi-Tier Submission: Bronze, Silver, and Gold**
>
> **Participant:** Eman Iqbal  
> **Hackathon:** Personal AI Employee Hackathon 0  
> **Theme:** Building Autonomous FTEs in 2026

---

## 📋 Submission Overview

This repository contains a **complete multi-tier submission** for Hackathon 0, demonstrating progressive levels of AI employee automation capabilities.

| Tier | Status | Description |
|------|--------|-------------|
| 🥉 **Bronze** | ✅ Complete | Core automation with file watcher and AI agent |
| 🥈 **Silver** | ✅ Complete | Advanced watchers + MCP server integration |
| 🥇 **Gold** | ✅ Complete | Full social media automation + advanced workflows |

---

## 🚀 Quick Navigation

### Tier Folders

- **[Bronze Tier](./bronze-tier/)** - Core automation foundation
- **[Silver Tier](./silver-tier/)** - Advanced integration
- **[Gold Tier](./gold-tier/)** - Full automation suite

### Documentation

- **[SECURITY_DISCLOSURE.md](./bronze-tier/SECURITY_DISCLOSURE.md)** - Security practices
- **[DEMO_SCRIPT.md](./bronze-tier/DEMO_SCRIPT.md)** - Demo recording guide
- **[SUBMISSION_CHECKLIST.md](./bronze-tier/SUBMISSION_CHECKLIST.md)** - Verification checklist

---

## 🎯 Tier Comparison

### 🥉 Bronze Tier - Core Foundation

**Requirements Met:**
- ✅ FileSystem Watcher - Monitors file drop folder
- ✅ AI Agent Integration - Claude Code for task processing
- ✅ Basic Folder Structure - Inbox, Needs_Action, Done
- ✅ TUI Dashboard - Professional terminal interface
- ✅ Workflow Tracking - Complete audit trail

**Key Files:**
```
bronze-tier/
├── watchers/filesystem_watcher.py
├── orchestrator.py
├── workflow_processor.py
├── tui_dashboard.py
└── AI_Employee_Vault/
```

---

### 🥈 Silver Tier - Advanced Integration

**All Bronze Features +:**

**Additional Watchers:**
- ✅ Gmail Watcher - Monitor email inbox
- ✅ WhatsApp Watcher - Monitor messages

**MCP Servers:**
- ✅ Email MCP - Send/read emails
- ✅ LinkedIn MCP - Post updates, engage network
- ✅ Browser MCP - Web automation

**Human-in-the-Loop:**
- ✅ Approval workflow - Pending_Approval, Approved, Rejected folders
- ✅ Human review before external actions

**Key Files:**
```
silver-tier/
├── watchers/
│   ├── filesystem_watcher.py
│   ├── gmail_watcher.py
│   └── whatsapp_watcher.py
└── mcp-servers/
    ├── email-mcp/
    ├── linkedin-mcp/
    └── browser-mcp/
```

---

### 🥇 Gold Tier - Full Automation

**All Silver Features +:**

**Advanced MCP Servers:**
- ✅ Twitter MCP - Post tweets, engage mentions
- ✅ Facebook MCP - Page posts, insights
- ✅ Instagram MCP - Posts, stories, engagement
- ✅ Odoo MCP - Invoice creation, accounting

**Social Media Automation:**
- ✅ Cross-platform posting
- ✅ Content calendar
- ✅ Scheduled posts
- ✅ Analytics dashboard

**Advanced Workflows:**
- ✅ Multi-step workflows
- ✅ Conditional processing
- ✅ Error recovery
- ✅ Task prioritization

**Key Files:**
```
gold-tier/
├── watchers/
│   ├── social_poster.py
│   ├── linkedin_poster.py
│   ├── post_facebook.py
│   ├── instagram_poster.py
│   └── post_twitter.py
└── mcp-servers/
    ├── twitter-mcp/
    ├── facebook-mcp/
    ├── instagram-mcp/
    └── odoo-mcp/
```

---

## 🏗️ Architecture Overview

### Three-Tier Workflow

```
┌─────────────────────────────────────────────────────────────────┐
│                    AI EMPLOYEE ARCHITECTURE                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  PERCEPTION          REASONING            ACTION                │
│  ┌─────────┐       ┌──────────┐        ┌──────────┐            │
│  │ Watchers│──────▶│ AI Agent │───────▶│Orchestrator│           │
│  │(File/   │       │(Claude   │        │(Workflow  │            │
│  │Email/   │       │  Code)   │        │  Mgmt)   │            │
│  │Social)  │       └──────────┘        └──────────┘            │
│  └─────────┘            │                    │                  │
│       │                 │                    │                  │
│       ▼                 ▼                    ▼                  │
│  ┌─────────┐      ┌──────────┐         ┌──────────┐            │
│  │  Inbox  │      │  Plans/  │         │   Done/  │            │
│  │  Drop   │      │ Briefings│         │  Archive │            │
│  └─────────┘      └──────────┘         └──────────┘            │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Component Flow

1. **Perception Layer** - Watchers detect inputs (files, emails, messages)
2. **Reasoning Layer** - Claude Code processes tasks and creates plans
3. **Action Layer** - Orchestrator executes and coordinates workflows
4. **Storage Layer** - Obsidian vault maintains complete audit trail

---

## 🛡️ Security

### Credential Protection

**Multi-Layer Git Ignore:**
- Root `.gitignore` - Global protection
- Tier `.gitignore` - Tier-specific protection
- Subdirectory `.gitignore` - Folder-specific protection

**Protected Files:**
```
.env                    # Environment variables
credentials.json        # OAuth credentials
token.json             # Access tokens
mcp.json               # MCP server configs
*.key, *.pem, *.crt    # Certificates and keys
```

### Security Measures

- ✅ No hardcoded secrets in code
- ✅ Environment-based configuration
- ✅ Local-first processing
- ✅ Human-in-the-loop approval
- ✅ Complete audit logging

See **[SECURITY_DISCLOSURE.md](./bronze-tier/SECURITY_DISCLOSURE.md)** for full details.

---

## 📦 Installation

### Prerequisites

- **Python 3.13+**
- **Node.js v24+**
- **Claude Code CLI**
- **Obsidian v1.10.6+**

### Quick Start

```bash
# Clone repository
git clone <your-repo-url>
cd hackathon-0

# Choose your tier
cd bronze-tier  # or silver-tier or gold-tier

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env

# Open Obsidian vault
# Select AI_Employee_Vault folder
```

---

## 💻 Usage

### Running the AI Employee

#### Bronze Tier
```bash
# Start TUI Dashboard
python orchestrator.py ./AI_Employee_Vault --tui

# Run File Watcher
python watchers/filesystem_watcher.py ./AI_Employee_Vault ./file_drop
```

#### Silver Tier
```bash
# All Bronze features plus:

# Run Gmail Watcher
python watchers/gmail_watcher.py ./AI_Employee_Vault

# Run WhatsApp Watcher
python watchers/whatsapp_watcher.py ./AI_Employee_Vault
```

#### Gold Tier
```bash
# All Silver features plus:

# Run Social Media Automation
python watchers/social_poster.py ./AI_Employee_Vault

# Run LinkedIn Automation
python watchers/linkedin_poster.py ./AI_Employee_Vault
```

---

## 🎬 Demo Videos

### Video Outline (5-10 minutes each)

1. **Introduction** (1 min) - Project overview
2. **Setup** (2 min) - Installation and configuration
3. **File Watcher** (2 min) - Live file detection demo
4. **TUI Dashboard** (2 min) - Interactive UI showcase
5. **AI Processing** (2 min) - Claude Code in action
6. **Security** (1 min) - Credential handling

See **[DEMO_SCRIPT.md](./bronze-tier/DEMO_SCRIPT.md)** for detailed recording guide.

---

## 📋 Submission Requirements

### ✅ All Requirements Met

| Requirement | Status | Location |
|-------------|--------|----------|
| GitHub Repository | ✅ Complete | This repository |
| README.md | ✅ Complete | Tier folders |
| Demo Video | 📝 To Record | See DEMO_SCRIPT.md |
| Security Disclosure | ✅ Complete | [SECURITY_DISCLOSURE.md](./bronze-tier/SECURITY_DISCLOSURE.md) |
| Tier Declaration | ✅ Complete | [TIER_DECLARATION.md](./bronze-tier/TIER_DECLARATION.md) |

---

## 📁 Repository Structure

```
hackathon-0/
├── bronze-tier/              # 🥉 Bronze Tier Submission
│   ├── AI_Employee_Vault/
│   ├── watchers/
│   ├── orchestrator.py
│   ├── workflow_processor.py
│   ├── tui_dashboard.py
│   ├── SUBMISSION_README.md
│   ├── TIER_DECLARATION.md
│   ├── SECURITY_DISCLOSURE.md
│   ├── DEMO_SCRIPT.md
│   └── SUBMISSION_CHECKLIST.md
│
├── silver-tier/              # 🥈 Silver Tier Submission
│   ├── AI_Employee_Vault/
│   ├── watchers/
│   │   ├── filesystem_watcher.py
│   │   ├── gmail_watcher.py
│   │   └── whatsapp_watcher.py
│   ├── mcp-servers/
│   │   ├── email-mcp/
│   │   ├── linkedin-mcp/
│   │   └── browser-mcp/
│   ├── orchestrator.py
│   ├── workflow_processor.py
│   ├── tui_dashboard.py
│   ├── TIER_DECLARATION.md
│   ├── SECURITY_DISCLOSURE.md
│   └── DEMO_SCRIPT.md
│
├── gold-tier/                # 🥇 Gold Tier Submission
│   ├── AI_Employee_Vault/
│   ├── watchers/
│   │   ├── filesystem_watcher.py
│   │   ├── gmail_watcher.py
│   │   ├── whatsapp_watcher.py
│   │   ├── social_poster.py
│   │   ├── linkedin_poster.py
│   │   ├── post_facebook.py
│   │   ├── instagram_poster.py
│   │   └── post_twitter.py
│   ├── mcp-servers/
│   │   ├── email-mcp/
│   │   ├── linkedin-mcp/
│   │   ├── twitter-mcp/
│   │   ├── facebook-mcp/
│   │   ├── instagram-mcp/
│   │   └── odoo-mcp/
│   ├── orchestrator.py
│   ├── workflow_processor.py
│   ├── tui_dashboard.py
│   ├── TIER_DECLARATION.md
│   ├── SECURITY_DISCLOSURE.md
│   └── DEMO_SCRIPT.md
│
├── .gitignore                # Global git ignore
└── README.md                 # This file
```

---

## 🏆 Submission Summary

**Participant:** Eman Iqbal  
**Project:** AI Employee - Multi-Tier Submission  
**Hackathon:** Personal AI Employee Hackathon 0  
**Theme:** Building Autonomous FTEs in 2026  

### Tiers Submitted

- 🥉 **Bronze Tier** - Core automation foundation ✅
- 🥈 **Silver Tier** - Advanced integration ✅
- 🥇 **Gold Tier** - Full automation suite ✅

### Key Features

- **Multi-Tier Architecture** - Progressive complexity levels
- **Local-First Processing** - All data stays on user's machine
- **Human-in-the-Loop** - All actions require approval
- **Security-First** - No credentials committed
- **Production-Ready** - Tested and documented

---

## 📚 Resources

- [Claude Code Documentation](https://docs.anthropic.com/claude-code/)
- [Obsidian](https://obsidian.md/)
- [Hackathon Blueprint](./bronze-tier/Personal%20AI%20Employee%20Hackathon%200_%20Building%20Autonomous%20FTEs%20in%202026.txt)

---

*Built with ❤️ using Claude Code, Python, and Obsidian*  
*Hackathon 0 - Building Autonomous FTEs in 2026*

**Participant:** Eman Iqbal
"# Full-Time-AI-Employee" 
