# ⚡ Quick Start - AI Employee

## 🎯 Run in VS Code (3 Steps)

### Step 1: Open Project
```
File → Open Folder → /mnt/d/hackathons/hackathon-0/bronze-tier
```

### Step 2: Activate Environment
Open terminal (`Ctrl + `` `):
```bash
source venv/bin/activate
```

### Step 3: Run 2 Components

**Terminal 1 - Watcher:**
```bash
python watchers/filesystem_watcher.py ./AI_Employee_Vault ./file_drop
```

**Terminal 2 - Dashboard:**
```bash
python orchestrator.py ./AI_Employee_Vault --tui
```

---

## 🎮 Test It

```bash
echo "Test task" > file_drop/test.txt
```

Watch it appear in the dashboard!

---

## ⌨️ Dashboard Controls

- `1` - Process tasks
- `r` - Refresh
- `q` - Quit

---

## 📚 More Info

- **VS Code Setup:** [VS_CODE_SETUP.md](./VS_CODE_SETUP.md)
- **TUI Guide:** [TUI_GUIDE.md](./TUI_GUIDE.md)
- **Full README:** [README.md](./README.md)
