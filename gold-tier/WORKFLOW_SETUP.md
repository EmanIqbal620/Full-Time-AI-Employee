# Workflow System Setup - Quick Reference

## What Changed

✅ **Qwen-specific files hidden** - Moved to `.qwen/` folder (hidden from main view)
✅ **Workflow system implemented** - 3-tier architecture: Inbox → Watcher → Processor → Done
✅ **Status tracking added** - `workflow_state.json` tracks pending/in_progress/done
✅ **Activity logging** - All actions logged to `AI_Employee_Vault/Logs/`

## Folder Structure

```
bronze-tier/
├── watchers/
│   └── filesystem_watcher.py    # Tier 2: Watcher
├── workflow_processor.py         # Tier 3: Processor
├── orchestrator.py               # Master coordinator + TUI
├── workflow_state.json           # Status tracking
├── run_workflow.sh               # Easy launcher
├── WORKFLOW_GUIDE.md             # Full documentation
│
├── AI_Employee_Vault/
│   ├── Inbox/                    # Tier 1: Incoming
│   ├── Needs_Action/             # Tier 2: Pending
│   ├── Done/                     # Tier 3: Completed
│   └── Logs/                     # Activity logs
│
└── .qwen/                        # Hidden - Qwen docs (not required)
```

## Quick Start Commands

### Option 1: Easy Launcher (Recommended)
```bash
./run_workflow.sh
```

### Option 2: Manual Start
```bash
# Terminal 1 - Start Watcher
source venv/bin/activate
python watchers/filesystem_watcher.py ./AI_Employee_Vault ./file_drop

# Terminal 2 - Start Processor
source venv/bin/activate
python workflow_processor.py ./AI_Employee_Vault
```

### Option 3: Continuous Mode
```bash
./run_workflow.sh --continuous
```

## Workflow Status

Check current status:
```bash
python workflow_processor.py ./AI_Employee_Vault --status
```

View workflow state:
```bash
cat workflow_state.json | python -m json.tool
```

## Status Meanings

| Status | Meaning |
|--------|---------|
| `pending` | Waiting in queue |
| `processing` | Currently being worked on |
| `done` | Completed successfully |
| `failed` | Error occurred (will retry) |

## Test It

1. Drop a test file:
```bash
echo "Summarize this document" > file_drop/test.txt
```

2. Check status:
```bash
python workflow_processor.py ./AI_Employee_Vault --status
```

3. View logs:
```bash
cat AI_Employee_Vault/Logs/$(date +%Y-%m-%d).md
```

## Files Overview

| File | Purpose |
|------|---------|
| `watchers/filesystem_watcher.py` | Monitors file_drop folder |
| `workflow_processor.py` | Processes tasks with AI |
| `orchestrator.py` | Master coordinator + TUI dashboard |
| `workflow_state.json` | Tracks all tasks and status |
| `run_workflow.sh` | Easy launcher script |
| `WORKFLOW_GUIDE.md` | Full documentation |

## Requirements

All dependencies in `requirements.txt`:
```bash
pip install -r requirements.txt
```

Key packages:
- `watchdog` - File monitoring
- `rich` - TUI dashboard

---

**No Qwen-specific dependencies required** - System works with any AI agent (Qwen Code, Claude Code, or custom).

**Last Updated:** 2026-02-27
