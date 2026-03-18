# AI Employee - TUI Dashboard Guide

## 🎨 Launch the Dashboard

### Interactive Mode (Recommended)
```bash
cd /mnt/d/hackathons/hackathon-0/bronze-tier
source venv/bin/activate
python orchestrator.py ./AI_Employee_Vault --tui
```

### Quick Snapshot (Single View)
```bash
python orchestrator.py ./AI_Employee_Vault --dashboard
```

## 📋 Dashboard Layout

```
╭────────────────────────────────────────────────╮
│ 🤖 AI Employee Dashboard                       │
╰────────────────────────────────────────────────╯
╭─────────────────── Status ─────────────────────╮
│ 📥 Inbox          1        1                   │
│ 📋 Needs Action   0        ✓ Clear             │
│ ⏳ Pending        0        ✓ Clear             │
│ ✅ Done Today     4        ▲4                  │
╰────────────────────────────────────────────────╯
╭────────────── Priority Tasks ──────────────────╮
│ (Lists pending tasks with age)                 │
╰────────────────────────────────────────────────╯
╭────────────── Recent Activity ─────────────────╮
│ 01:05  FILE_invoice                            │
│ 01:00  FILE_clean_test                         │
╰────────────────────────────────────────────────╯
╭────── System ──────╮╭────── Actions ──────────╮
│ File Watcher  Ready││ [1] Process Tasks       │
│ Dashboard    Active││ [2] Update Dashboard    │
│ Security   Dry-Run││ [3] View Logs           │
│ Logging   Recording││ [r] Refresh             │
╰────────────────────╯╰─────────────────────────╯
```

## ⌨️ Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `1` | Process pending tasks |
| `2` | Update dashboard |
| `3` | View logs |
| `r` | Refresh display |
| `q` | Quit |

## 📊 Status Indicators

| Symbol | Meaning |
|--------|---------|
| `✓ Clear` | No items (good!) |
| `1-4` (green) | Few items |
| `5-9` (yellow) | Moderate backlog |
| `10+` (red) | Needs attention |

## 🔄 Workflow

1. **Drop a file** in `file_drop/` folder
2. **Watcher detects** it → creates task in `Needs_Action/`
3. **Dashboard shows** it in "Priority Tasks"
4. **Press `1`** to process with Claude Code
5. **Task moves** to `Done/` → shows in "Recent Activity"

## 🛠️ Troubleshooting

### Dashboard looks broken/wide
- Resize your terminal to at least 80 columns
- The TUI auto-adjusts to terminal width

### "rich library not installed"
```bash
pip install -r requirements.txt
```

### No tasks showing
- Check if `file_drop/` has files
- Verify watcher is running: `python watchers/filesystem_watcher.py`

---

*Built with ❤️ using the `rich` library for beautiful terminal UIs*
