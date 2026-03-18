# 🚀 VS Code Quick Start Guide

## ⚡ Quick Setup (First Time Only)

### 1. Open Project in VS Code
```
File → Open Folder → Select: /mnt/d/hackathons/hackathon-0/bronze-tier
```

### 2. Open Workspace File
```
File → Open Workspace from File → Select: AI_Employee.code-workspace
```

### 3. Activate Python Environment
Open terminal (`Ctrl + `` `) and run:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Install Claude Code
```bash
npm install -g @anthropic-ai/claude-code
```

---

## 🎯 Run the Project (Every Time)

### Method 1: Using VS Code Tasks (Recommended)

1. **Open Tasks Menu:**
   ```
   Terminal → Run Task...
   ```
   Or press: `Ctrl + Shift + P` → Type "Run Task"

2. **Run These 2 Tasks (in order):**

   **Task 1: Start File Watcher**
   ```
   🚀 Run Filesystem Watcher
   ```
   → Opens in terminal panel (leave it running)

   **Task 2: Open Dashboard**
   ```
   📊 Run TUI Dashboard
   ```
   → Opens in new terminal panel

---

### Method 2: Using Run/Debug (F5)

1. **Press `F5`** or click Run → Start Debugging
2. **Select configuration:**
   - `🚀 Run Filesystem Watcher` - Start first
   - `📊 Run TUI Dashboard` - Open new terminal and run second

---

### Method 3: Manual Terminal Commands

**Terminal 1 - Watcher:**
```bash
source venv/bin/activate
python watchers/filesystem_watcher.py ./AI_Employee_Vault ./file_drop
```

**Terminal 2 - Dashboard:**
```bash
source venv/bin/activate
python orchestrator.py ./AI_Employee_Vault --tui
```

---

## 🧪 Test the System

### Option 1: VS Code Task
```
Terminal → Run Task → 🧪 Test: Drop Test File
```

### Option 2: Manual
```bash
echo "Remember to call John at 3pm" > file_drop/reminder.txt
```

### What Should Happen:
1. ✅ Watcher detects the file
2. ✅ Creates task in `AI_Employee_Vault/Needs_Action/`
3. ✅ Dashboard shows it in "Priority Tasks"
4. ✅ Press `1` in dashboard to process

---

## ⌨️ TUI Dashboard Controls

| Key | Action |
|-----|--------|
| `1` | Process pending tasks |
| `2` | Update dashboard |
| `3` | View logs |
| `r` | Refresh display |
| `q` | Quit |

---

## 📁 Project Structure

```
bronze-tier/
├── orchestrator.py              # Main controller + TUI
├── watchers/
│   └── filesystem_watcher.py    # Monitors file_drop/
├── file_drop/                   # Drop files here
├── AI_Employee_Vault/           # Obsidian vault
│   ├── Inbox/                   # Incoming items
│   ├── Needs_Action/            # Pending tasks
│   ├── Done/                    # Completed tasks
│   └── Dashboard.md             # Status dashboard
├── venv/                        # Python virtual environment
├── .vscode/
│   └── tasks.json               # VS Code tasks
└── AI_Employee.code-workspace   # VS Code workspace
```

---

## 🐛 Troubleshooting

### "venv not found"
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### "rich library not installed"
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### "Claude Code not found"
```bash
npm install -g @anthropic-ai/claude-code
```

### Watcher not detecting files
1. Check terminal for errors
2. Verify `file_drop/` folder exists
3. Restart watcher task

### Dashboard not updating
1. Press `r` to refresh
2. Check if orchestrator is running
3. Verify vault path is correct

---

## 🎯 Typical Workflow

1. **Start VS Code** → Open workspace
2. **Run Task:** `🚀 Run Filesystem Watcher` (Terminal 1)
3. **Run Task:** `📊 Run TUI Dashboard` (Terminal 2)
4. **Drop files** in `file_drop/` folder
5. **Watch dashboard** for new tasks
6. **Press `1`** to process tasks
7. **Press `q`** to quit when done

---

*Happy automating! 🤖*
