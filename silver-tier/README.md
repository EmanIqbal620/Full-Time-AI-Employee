# AI Employee - Bronze Tier

Your Personal AI Employee built with Claude Code and Obsidian. This is a **local-first, agent-driven, human-in-the-loop** automation system.

## Quick Start

### Prerequisites

- Python 3.13+
- Node.js v24+
- **Qwen Code** (installed) or Claude Code subscription
- Obsidian v1.10.6+

### Installation

1. **Clone or download this project**

2. **Install Python dependencies:**
   ```bash
   cd /mnt/d/hackathons/hackathon-0/bronze-tier
   pip install -r requirements.txt
   ```

3. **Install AI Agent (Qwen Code - Already Installed!):**
   ```bash
   # You already have Qwen Code installed!
   qwen --version
   
   # Alternative: Claude Code (optional fallback)
   npm install -g @anthropic-ai/claude-code
   ```

4. **Set up environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Open the vault in Obsidian:**
   - Open Obsidian
   - Click "Open folder as vault"
   - Select `AI_Employee_Vault`

### Running the AI Employee

#### 🎨 Option 1: Interactive TUI Dashboard (Recommended)
```bash
python orchestrator.py /mnt/d/hackathons/hackathon-0/bronze-tier/AI_Employee_Vault --tui
```

#### 📊 Option 2: View Dashboard Snapshot
```bash
python orchestrator.py /mnt/d/hackathons/hackathon-0/bronze-tier/AI_Employee_Vault --dashboard
```

#### Option 3: Run the Orchestrator (Single Cycle)
```bash
python orchestrator.py /mnt/d/hackathons/hackathon-0/bronze-tier/AI_Employee_Vault
```

#### Option 4: Run Continuously
```bash
python orchestrator.py /mnt/d/hackathons/hackathon-0/bronze-tier/AI_Employee_Vault --continuous --interval 60
```

#### Option 5: Run the File System Watcher
```bash
# Create a file_drop folder
mkdir -p file_drop

# Run the watcher
python watchers/filesystem_watcher.py /mnt/d/hackathons/hackathon-0/bronze-tier/AI_Employee_Vault /mnt/d/hackathons/hackathon-0/bronze-tier/file_drop
```

## 🎨 TUI Dashboard

The **Interactive TUI Dashboard** provides a beautiful, organized terminal interface:

- 📊 **Real-time status** - See inbox, tasks, and completions at a glance
- 🎯 **Priority tasks** - What needs your attention now
- ✅ **Recent activity** - Track what was completed
- ⚡ **Quick actions** - Process tasks with keyboard shortcuts

See [TUI_GUIDE.md](./TUI_GUIDE.md) for full documentation.

## 💻 VS Code Setup

For the best development experience:

1. **Open Workspace:** `File → Open Workspace → AI_Employee.code-workspace`
2. **Run Tasks:** `Terminal → Run Task...`
   - `🚀 Run Filesystem Watcher` (Terminal 1)
   - `📊 Run TUI Dashboard` (Terminal 2)

See [VS_CODE_SETUP.md](./VS_CODE_SETUP.md) for detailed instructions.

## Folder Structure

```
bronze-tier/
├── AI_Employee_Vault/       # Obsidian vault
│   ├── Inbox/               # Files dropped for processing
│   ├── Needs_Action/        # Pending tasks (auto-created by watchers)
│   ├── Done/                # Completed tasks
│   ├── Pending_Approval/    # Awaiting human approval
│   ├── Approved/            # Approved actions ready for execution
│   ├── Accounting/          # Financial records
│   ├── Briefings/           # CEO briefings
│   ├── Plans/               # Task plans
│   ├── Dashboard.md         # Main dashboard
│   ├── Company_Handbook.md  # Rules and guidelines
│   └── Business_Goals.md    # Your business objectives
├── watchers/
│   ├── base_watcher.py      # Base class for all watchers
│   └── filesystem_watcher.py # Monitors file drop folder
├── orchestrator.py          # Main orchestrator
├── .env.example             # Environment template
└── README.md                # This file
```

## How It Works

### Architecture: Perception → Reasoning → Action

1. **Perception (Watchers)**: Lightweight Python scripts monitor inputs
   - FileSystemWatcher: Monitors drop folder for new files
   - (Future: GmailWatcher, WhatsAppWatcher)

2. **Reasoning (Claude Code)**: Processes tasks and creates plans
   - Reads task files from Needs_Action
   - Creates action plans
   - Moves completed tasks to Done

3. **Action (Orchestrator)**: Executes and coordinates
   - Updates Dashboard.md
   - Manages task flow
   - Handles approvals

### Workflow Example

1. **Drop a file** in the `file_drop/` folder
2. **FileSystemWatcher** detects it and creates an action file in `Needs_Action/`
3. **Orchestrator** picks up the task and triggers Claude Code
4. **Claude Code** processes the task and moves it to `Done/`
5. **Dashboard.md** is updated with the latest status

## Configuration

Edit `.env` to customize:

| Variable | Description | Default |
|----------|-------------|---------|
| `VAULT_PATH` | Path to Obsidian vault | Required |
| `FILE_DROP_PATH` | Folder to watch for files | Required |
| `DRY_RUN` | Prevent external actions | `true` |
| `LOG_LEVEL` | Logging verbosity | `INFO` |

## Testing

### Test the File System Watcher

1. Start the watcher:
   ```bash
   python watchers/filesystem_watcher.py \
     /mnt/d/hackathons/hackathon-0/bronze-tier/AI_Employee_Vault \
     /mnt/d/hackathons/hackathon-0/bronze-tier/file_drop
   ```

2. Drop a test file:
   ```bash
   echo "Test content" > file_drop/test.txt
   ```

3. Check `AI_Employee_Vault/Needs_Action/` for a new action file

### Test the Orchestrator

```bash
python orchestrator.py \
  /mnt/d/hackathons/hackathon-0/bronze-tier/AI_Employee_Vault \
  --dry-run
```

## Next Steps (Silver Tier)

To upgrade to Silver Tier, add:

- [ ] Gmail Watcher (monitor inbox for important emails)
- [ ] WhatsApp Watcher (monitor messages for keywords)
- [ ] MCP Server integration (send emails, browser automation)
- [ ] Human-in-the-loop approval workflow
- [ ] Scheduled tasks via cron/Task Scheduler

## Troubleshooting

### Claude Code not found
```bash
npm install -g @anthropic-ai/claude-code
```

### Python dependencies missing
```bash
pip install watchdog
```

### Permission errors
Ensure you have read/write access to the vault folder.

## Security Notes

- ⚠️ **Never commit `.env`** - Contains sensitive credentials
- ⚠️ **Use DRY_RUN=true** during development
- ⚠️ **Review all actions** before approving
- ⚠️ **Keep credentials** in secure secret manager

## Resources

- [Hackathon Blueprint](./Personal%20AI%20Employee%20Hackathon%200_%20Building%20Autonomous%20FTEs%20in%202026.txt)
- [Claude Code Docs](https://docs.anthropic.com/claude-code/)
- [Obsidian](https://obsidian.md/)
- [Ralph Wiggum Pattern](https://github.com/anthropics/claude-code/tree/main/.claude/plugins/ralph-wiggum)

---

*Built for Personal AI Employee Hackathon 0 - Bronze Tier*
