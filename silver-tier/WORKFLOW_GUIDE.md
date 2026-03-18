# AI Employee Workflow System

## Overview

This system implements a **3-tier workflow** for autonomous task processing:

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│    INBOX    │ ──→ │   WATCHER   │ ──→ │  PROCESSOR  │
│  (Incoming) │     │ (Detection) │     │  (AI Agent) │
└─────────────┘     └─────────────┘     └─────────────┘
                           │
                           ↓
                    ┌─────────────┐
                    │    DONE     │
                    │ (Completed) │
                    └─────────────┘
```

## Workflow Tiers

### 1. Inbox Tier
- **Purpose**: Receive incoming items (files, emails, triggers)
- **Location**: `AI_Employee_Vault/Inbox/`
- **Status**: `pending`

### 2. Watcher Tier
- **Purpose**: Monitor inbox and create action items
- **Script**: `watchers/filesystem_watcher.py`
- **Location**: `AI_Employee_Vault/Needs_Action/`
- **Status**: `pending` → `processing`

### 3. Processor Tier
- **Purpose**: AI agent processes tasks
- **Script**: `workflow_processor.py` or `orchestrator.py`
- **Location**: `AI_Employee_Vault/Done/`
- **Status**: `processing` → `done`

## Quick Start

### Step 1: Start the Watcher
```bash
cd /mnt/d/hackathons/hackathon-0/bronze-tier
source venv/bin/activate
python watchers/filesystem_watcher.py ./AI_Employee_Vault ./file_drop
```

### Step 2: Process Tasks
```bash
# In a new terminal
source venv/bin/activate
python workflow_processor.py ./AI_Employee_Vault
```

### Step 3: Drop a Test File
```bash
echo "Review this document and summarize key points" > file_drop/test_task.txt
```

### Step 4: Check Workflow Status
```bash
python workflow_processor.py ./AI_Employee_Vault --status
```

## Workflow State Tracking

All workflow activity is tracked in `workflow_state.json`:

```json
{
  "workflow_version": "1.0",
  "last_updated": "2026-02-27T...",
  "tiers": {
    "inbox": {"status_counts": {...}},
    "watcher": {"status_counts": {...}},
    "processor": {"status_counts": {...}}
  },
  "tasks": {
    "FILE_abc123_20260227_120000": {
      "name": "test_task.txt",
      "tier": "watcher",
      "status": "pending",
      "created": "2026-02-27T12:00:00",
      "history": [
        {"timestamp": "...", "from": "inbox", "to": "watcher"}
      ]
    }
  },
  "statistics": {
    "total_received": 1,
    "total_processed": 0,
    "total_pending": 1
  }
}
```

## Status Transitions

```
pending → in_progress → done
   ↓          ↓
   └────→ failed (error handling)
```

## Folder Structure

```
AI_Employee_Vault/
├── Inbox/              # Tier 1: Incoming items
├── Needs_Action/       # Tier 2: Watcher created action files
├── Done/               # Tier 3: Processor completed tasks
├── Pending_Approval/   # Awaiting human review
├── Approved/           # Approved for execution
├── Rejected/           # Rejected items
├── Logs/               # Activity logs
└── Dashboard.md        # Status overview
```

## Scripts

| Script | Tier | Purpose |
|--------|------|---------|
| `watchers/filesystem_watcher.py` | Watcher | Monitors file_drop folder |
| `workflow_processor.py` | Processor | AI task processing |
| `orchestrator.py` | Master | Coordinates all tiers + TUI |

## Usage Examples

### Run Single Processing Cycle
```bash
python workflow_processor.py ./AI_Employee_Vault
```

### Run Continuous Processing
```bash
python workflow_processor.py ./AI_Employee_Vault --continuous --interval 30
```

### Launch Interactive Dashboard
```bash
python orchestrator.py ./AI_Employee_Vault --tui
```

### View Status Snapshot
```bash
python workflow_processor.py ./AI_Employee_Vault --status
```

### Dry Run (No Execution)
```bash
python workflow_processor.py ./AI_Employee_Vault --dry-run
```

## Monitoring

### Check Workflow State
```bash
cat workflow_state.json | python -m json.tool
```

### View Activity Logs
```bash
cat AI_Employee_Vault/Logs/$(date +%Y-%m-%d).md
```

### View Dashboard
```bash
cat AI_Employee_Vault/Dashboard.md
```

## Error Handling

- Tasks that fail are marked as `failed` in workflow state
- Error details logged to `Logs/` folder
- Tasks return to `pending` status for retry
- Statistics track `processing_errors`

## Best Practices

1. **Start Watcher First**: Ensure watcher is running before dropping files
2. **Monitor Logs**: Check `Logs/` folder for activity
3. **Review Dashboard**: Use `--tui` for real-time monitoring
4. **Handle Approvals**: Review `Pending_Approval/` folder regularly
5. **Clean Done Folder**: Archive completed tasks periodically

## Troubleshooting

### Watcher Not Detecting Files
- Ensure watcher is running: `ps aux | grep filesystem_watcher`
- Check file_drop folder permissions
- Verify watchdog library: `pip install watchdog`

### Processor Not Running
- Check AI agent availability: `qwen --version` or `claude --version`
- Verify vault path is correct
- Check Logs folder for errors

### Workflow State Corrupted
- Delete `workflow_state.json` to reset
- State rebuilds automatically from folder contents

---

**Built for Hackathon Bronze Tier**
**Workflow Version**: 1.0
**Last Updated**: 2026-02-27
