# 🚀 Quick Start Guide

> **Get your AI Employee running in 5 minutes!**

---

## ⚡ 1-Minute Setup

### Step 1: Open in VS Code
```bash
code /mnt/d/hackathons/hackathon-0/bronze-tier/AI_Employee.code-workspace
```

### Step 2: Open Terminal
Press `Ctrl+`` ` in VS Code

### Step 3: Activate Environment
```bash
cd AI_Employee_Vault/watcher_scripts
source .venv/bin/activate
```

### Step 4: Run Watcher
```bash
python filesystem_watcher.py
```

✅ **Done!** Your AI Employee is now watching for files!

---

## 🎯 How It Works

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐     ┌─────────────┐
│   Drop      │ ──► │   Watcher    │ ──► │   Create    │ ──► │   Process   │
│   File      │     │   Detects    │     │   Task      │     │   & Move    │
│  in Inbox/  │     │              │     │  in Needs/  │     │   to Done/  │
└─────────────┘     └──────────────┘     └─────────────┘     └─────────────┘
```

---

## 📁 Folder Structure

```
AI_Employee_Vault/
├── 📥 Inbox/           ← Drop files here
├── 📋 Needs_Action/    ← Pending tasks (auto-created)
├── ✅ Done/            ← Completed tasks
├── 📊 Dashboard.md     ← Live status (open preview!)
├── 📚 Company_Handbook.md
├── 🎯 Business_Goals.md
└── 📂 skills/          ← Skill definitions
```

---

## 🎮 Interactive Demo

### Test It Works (30 seconds)

**Terminal 1 - Run Watcher:**
```bash
cd AI_Employee_Vault/watcher_scripts
source .venv/bin/activate
python filesystem_watcher.py
```

**Terminal 2 - Drop File:**
```bash
echo "Test content" > AI_Employee_Vault/Inbox/demo.txt
```

**Watch Terminal 1 - See Magic:**
```
[2026-02-27 00:00:00] New file detected: demo.txt
Created action file for: demo.txt
```

**Check in VS Code:**
- `Needs_Action/` now has `FILE_demo.md`!
- Open `Dashboard.md` and press `Ctrl+Shift+V` to see updated counts!

---

## 🎯 Daily Workflow

### Morning (8 AM)
1. Open `Dashboard.md` preview
2. Run `read-inbox` skill to see pending items
3. Prioritize and process tasks

### During Day
4. Drop files into `Inbox/` as needed
5. Watcher auto-creates tasks
6. Process each task using skills

### Evening (6 PM)
7. Run `update-dashboard` skill
8. Review `activity_log.md`
9. Close watcher (`Ctrl+C`)

---

## 📋 Skill Commands Cheat Sheet

| What You Say | What It Does |
|--------------|--------------|
| "Check inbox" | Lists all pending tasks |
| "Process this email" | Triage and draft reply |
| "Mark as done" | Move to Done/ + log |
| "Update dashboard" | Refresh status display |

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| Watcher not starting | Run `source .venv/bin/activate` first |
| Files not detected | Check `VAULT_PATH` in `.env` |
| Dashboard not updating | Run `update-dashboard` skill |

---

## 📞 Need Help?

1. Check `VS_CODE_SETUP.md` for detailed setup
2. Review `SKILLS_LIBRARY.md` for skill usage
3. Read `Company_Handbook.md` for rules

---

<div align="center">

**🎉 You're ready to go!**

Drop a file in `Inbox/` and watch your AI Employee work!

</div>
