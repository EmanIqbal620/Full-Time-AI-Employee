# 🏆 AI Employee - Hackathon 0 Submission

> **Your Personal AI Employee Built with Claude Code and Obsidian**
> 
> A **local-first, agent-driven, human-in-the-loop** automation system that acts as your autonomous FTE (Full-Time Employee).

![Tier](https://img.shields.io/badge/Tier-Bronze-orange)
![Python](https://img.shields.io/badge/Python-3.13+-blue)
![Status](https://img.shields.io/badge/Status-Production%20Ready-success)

---

## 📋 Table of Contents

- [Quick Start](#-quick-start)
- [Architecture Overview](#-architecture-overview)
- [Features](#-features)
- [Installation](#-installation)
- [Usage](#-usage)
- [Security](#-security)
- [Demo Video](#-demo-video)
- [Submission Requirements](#-submission-requirements)

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.13+**
- **Node.js v24+**
- **Claude Code** CLI installed
- **Obsidian v1.10.6+**

### 5-Minute Setup

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd hackathon-0/bronze-tier

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up environment
cp .env.example .env

# 4. Open vault in Obsidian
# Select AI_Employee_Vault folder
```

### Run Your AI Employee

```bash
# Start the TUI Dashboard (Recommended)
python orchestrator.py ./AI_Employee_Vault --tui

# Or run the file watcher
python watchers/filesystem_watcher.py ./AI_Employee_Vault ./file_drop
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
│  │ Watcher │──────▶│ AI Agent │───────▶│Orchestrator│           │
│  │(File/   │       │(Qwen Code│        │(Workflow  │            │
│  │  Email) │       │ /Claude) │        │  Mgmt)   │            │
│  └─────────┘       └──────────┘        └──────────┘            │
│       │                    │                    │               │
│       ▼                    ▼                    ▼               │
│  ┌─────────┐         ┌──────────┐        ┌──────────┐          │
│  │  Inbox  │         │  Plans/  │        │   Done/  │          │
│  │  Drop   │         │ Briefings│        │  Archive │          │
│  └─────────┘         └──────────┘        └──────────┘          │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Component Breakdown

| Component | File | Purpose |
|-----------|------|---------|
| **FileSystem Watcher** | `watchers/filesystem_watcher.py` | Monitors file drop folder for new items |
| **Orchestrator** | `orchestrator.py` | Coordinates workflow, manages task lifecycle |
| **Workflow Processor** | `workflow_processor.py` | Processes tasks using AI agents |
| **TUI Dashboard** | `tui_dashboard.py` | Beautiful terminal interface |
| **Skills Library** | `AI_Employee_Vault/skills/` | Pre-built AI capabilities |

### Data Flow

1. **Input Detection**: User drops file → `file_drop/` folder
2. **Watcher Action**: FileSystemWatcher detects → Creates action file in `Needs_Action/`
3. **AI Processing**: Orchestrator triggers Claude Code → Reads task, creates plan
4. **Execution**: Task completed → Moved to `Done/` folder
5. **Logging**: All actions logged → `Logs/` folder + `Dashboard.md` updated

---

## ✨ Features

### Core Features (Bronze Tier)

- ✅ **File System Watcher** - Real-time monitoring of drop folder
- ✅ **AI Agent Integration** - Claude Code integration
- ✅ **Vault Read/Write** - Full Obsidian integration
- ✅ **Workflow Tracking** - `workflow_state.json` for task lifecycle
- ✅ **TUI Dashboard** - Professional terminal UI with rich library
- ✅ **Skills Library** - Pre-built capabilities (read-inbox, triage-email, etc.)

### Advanced Features

- 📊 **Real-time Dashboard** - Live status updates
- 🎯 **Task Prioritization** - Color-coded urgency indicators
- ✅ **Activity Logging** - Complete audit trail
- ⚡ **Quick Actions** - Keyboard shortcuts for common tasks
- 🔐 **Security First** - `.env` based configuration, no hardcoded secrets

---

## 📦 Installation

### Step 1: Clone Repository

```bash
git clone <your-repo-url>
cd hackathon-0/bronze-tier
```

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Key packages:**
- `watchdog` - File system monitoring
- `rich` - Terminal UI
- `python-dotenv` - Environment management

### Step 3: Configure Environment

```bash
cp .env.example .env
```

Edit `.env`:

```env
# AI Employee Environment Variables
VAULT_PATH=/path/to/AI_Employee_Vault
FILE_DROP_PATH=/path/to/file_drop
DRY_RUN=true
LOG_LEVEL=INFO
```

### Step 4: Set Up Obsidian

1. Open Obsidian
2. Click **"Open folder as vault"**
3. Select `AI_Employee_Vault` folder
4. Install recommended plugins (optional):
   - Dataview
   - Templater

### Step 5: Verify Installation

```bash
# Check Python version
python --version  # Should be 3.13+

# Check Claude Code
claude --version

# Test watcher
python watchers/filesystem_watcher.py --help
```

---

## 💻 Usage

### Running the AI Employee

#### Option 1: TUI Dashboard (Recommended)

```bash
python orchestrator.py ./AI_Employee_Vault --tui
```

**Features:**
- Real-time status updates
- Interactive task management
- Color-coded indicators
- Keyboard shortcuts

#### Option 2: File System Watcher

```bash
# Start watcher
python watchers/filesystem_watcher.py ./AI_Employee_Vault ./file_drop

# In another terminal, drop a file
echo "Process this task" > file_drop/task.txt
```

#### Option 3: Single Cycle Processing

```bash
python orchestrator.py ./AI_Employee_Vault
```

#### Option 4: Continuous Mode

```bash
python orchestrator.py ./AI_Employee_Vault --continuous --interval 60
```

### AI Agent Integration

The system uses **Claude Code** for task processing:

```bash
# Claude Code processes tasks from Needs_Action folder
# Reads task files, creates plans, executes actions
# Moves completed tasks to Done folder
```

### VS Code Integration

For the best experience:

1. Open workspace: `File → Open Workspace → AI_Employee.code-workspace`
2. Run tasks from terminal panel:
   - `🚀 Run Filesystem Watcher`
   - `📊 Run TUI Dashboard`

See [VS_CODE_SETUP.md](./VS_CODE_SETUP.md) for details.

---

## 🔐 Security

### Credential Handling

**IMPORTANT:** This project follows strict security practices:

1. **No Hardcoded Secrets** - All credentials stored in `.env`
2. **Git Ignored** - `.env`, `credentials.json`, `token.json` blocked
3. **Local-First** - All processing happens on your machine
4. **Human-in-the-Loop** - All actions require approval

### Security Measures

| Measure | Implementation |
|---------|----------------|
| Environment Variables | `.env` file (never committed) |
| OAuth Tokens | Stored in `watcher_scripts/` (gitignored) |
| API Keys | Referenced via `${VAR}` syntax |
| Logs | Sanitized, no credentials logged |

### Pre-Push Checklist

```bash
# Verify no secrets staged
git status

# Check ignored files
git check-ignore -v .env
git check-ignore -v credentials.json
git check-ignore -v token.json

# Scan for secrets
grep -r "GOCSPX" . || echo "No Gmail secrets"
grep -r "ya29.a0" . || echo "No OAuth tokens"
```

See [SECURITY_DISCLOSURE.md](./SECURITY_DISCLOSURE.md) for full details.

---

## 🎬 Demo Video

### Watch the Demo

[📹 Demo Video Link](#) *(5-10 minutes)*

### Demo Outline

1. **Introduction** (1 min) - Project overview
2. **Setup** (2 min) - Installation and configuration
3. **File Watcher** (2 min) - Drop file, watch magic happen
4. **TUI Dashboard** (2 min) - Interactive demo
5. **AI Processing** (2 min) - Claude Code in action
6. **Security** (1 min) - Credential handling

See [DEMO_SCRIPT.md](./DEMO_SCRIPT.md) for recording guide.

---

## 📋 Submission Requirements

### ✅ Checklist

| Requirement | Status | Location |
|-------------|--------|----------|
| GitHub Repository | ✅ Ready | This repo |
| README.md | ✅ Complete | This file |
| Demo Video | 📝 To Record | See DEMO_SCRIPT.md |
| Security Disclosure | ✅ Complete | [SECURITY_DISCLOSURE.md](./SECURITY_DISCLOSURE.md) |
| Tier Declaration | ✅ Complete | [TIER_DECLARATION.md](./TIER_DECLARATION.md) |

### Tier Declaration

**Submitting:** 🥉 **BRONZE TIER**

**Criteria Met:**
- ✅ One working watcher (FileSystem Watcher)
- ✅ AI agent reading/writing to vault (Claude Code)
- ✅ Basic folder structure (Inbox, Needs_Action, Done)

See [TIER_DECLARATION.md](./TIER_DECLARATION.md) for full declaration.

---

## 📁 Project Structure

```
bronze-tier/
├── AI_Employee_Vault/       # Obsidian vault
│   ├── Inbox/               # Incoming items
│   ├── Needs_Action/        # Pending tasks
│   ├── Done/                # Completed tasks
│   ├── Pending_Approval/    # Awaiting approval
│   ├── Approved/            # Approved actions
│   ├── Rejected/            # Rejected items
│   ├── Accounting/          # Financial records
│   ├── Briefings/           # CEO briefings
│   ├── Plans/               # Task plans
│   ├── Logs/                # Activity logs
│   ├── skills/              # Skills library
│   ├── templates/           # Templates
│   ├── Dashboard.md         # Main dashboard
│   ├── Company_Handbook.md  # Guidelines
│   └── Business_Goals.md    # Objectives
├── watchers/
│   ├── base_watcher.py      # Base class
│   └── filesystem_watcher.py # File monitor
├── orchestrator.py          # Main orchestrator
├── workflow_processor.py    # Task processor
├── tui_dashboard.py         # Terminal UI
├── .env.example             # Environment template
├── .gitignore               # Git ignore rules
├── requirements.txt         # Python dependencies
├── README.md                # This file
├── SECURITY_DISCLOSURE.md   # Security docs
├── TIER_DECLARATION.md      # Tier declaration
└── DEMO_SCRIPT.md           # Demo recording guide
```

---

## 🧪 Testing

### Test File Watcher

```bash
# Terminal 1: Start watcher
python watchers/filesystem_watcher.py ./AI_Employee_Vault ./file_drop

# Terminal 2: Drop test file
echo "Test task" > file_drop/test.txt

# Check Needs_Action/ for new task file
```

### Test Orchestrator

```bash
python orchestrator.py ./AI_Employee_Vault --dashboard
```

### Test TUI Dashboard

```bash
python orchestrator.py ./AI_Employee_Vault --tui
```

---

## 🛠️ Troubleshooting

### Common Issues

**Qwen Code not found:**
```bash
# Verify installation
qwen --version

# Reinstall if needed
npm install -g @anthropic-ai/claude-code
```

**Python dependencies missing:**
```bash
pip install -r requirements.txt
```

**Permission errors:**
Ensure read/write access to vault folder.

**Watcher not detecting files:**
Check `FILE_DROP_PATH` in `.env` is correct.

---

## 📚 Resources

- [Hackathon Blueprint](./Personal%20AI%20Employee%20Hackathon%200_%20Building%20Autonomous%20FTEs%20in%202026.txt)
- [Claude Code Documentation](https://docs.anthropic.com/claude-code/)
- [Obsidian](https://obsidian.md/)
- [TUI Guide](./TUI_GUIDE.md)
- [Quick Start](./QUICK_START.md)

---

## 🏆 Submission Summary

**Project Name:** AI Employee - Bronze Tier  
**Hackathon:** Personal AI Employee Hackathon 0  
**Submission Date:** March 18, 2026  
**Tier:** 🥉 Bronze  

**Key Features:**
- Autonomous file system watcher
- AI-powered task processing with Claude Code
- Professional TUI dashboard
- Complete workflow tracking
- Security-first architecture

**Repository:** [Your GitHub Repo URL]  
**Demo Video:** [Your Demo Video URL]  

---

*Built with ❤️ using Claude Code, Python, and Obsidian*  
*Hackathon 0 - Building Autonomous FTEs in 2026*
