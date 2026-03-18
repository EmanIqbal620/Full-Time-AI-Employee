# 📚 AI Employee Skills Library

> **Quick reference for all available skills**

---

## 🎯 Core Skills

| Skill | Purpose | When to Use |
|-------|---------|-------------|
| 📥 **read-inbox** | Check pending items | "What needs to be done?" |
| 📧 **triage-email** | Process emails | "Handle my inbox" |
| ✅ **move-to-done** | Complete tasks | "Mark as done" |
| 🔄 **update-dashboard** | Refresh status | "Update dashboard" |

---

## 📥 Skill: read-inbox

**Location:** `skills/read-inbox/SKILL.md`

### Purpose
Read and summarize all pending items in Needs_Action/

### Use When
- "Check inbox"
- "What needs to be done?"
- "List pending tasks"

### Output
Summary table with Type, Subject, Priority, and recommended action order.

---

## 📧 Skill: triage-email

**Location:** `skills/triage-email/SKILL.md`

### Purpose
Process and categorize incoming emails, draft replies.

### Use When
- "Triage email"
- "Process inbox"
- "Reply to [sender]"

### Categories
| Category | Action |
|----------|--------|
| 💰 Finance | Invoice/payment related |
| ❓ Question | Reply needed |
| 📢 FYI | Archive only |
| 🗑️ Spam | Delete |

---

## ✅ Skill: move-to-done

**Location:** `skills/move-to-done/SKILL.md`

### Purpose
Mark task complete, move to Done/, log action.

### Use When
- "Mark as done"
- "Task is finished"
- "Complete this"

### Steps
1. Read task file
2. Append completion section
3. Move to Done/
4. Log in activity_log.md

---

## 🔄 Skill: update-dashboard

**Location:** `skills/update-dashboard/SKILL.md`

### Purpose
Refresh Dashboard.md with current status.

### Use When
- "Update dashboard"
- "Refresh status"
- After completing any task

### Updates
- Active Tasks count
- Completed Today count
- Pending Items list
- Recent Activity
- Alerts

---

## 🎓 Skill Usage Flow

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐     ┌──────────────┐
│  read-inbox │ ──► │ triage-email │ ──► │ move-to-done│ ──► │update-dashboard│
│  Check what │     │ Process &    │     │ Mark as     │     │ Refresh UI   │
│  needs done │     │ categorize   │     │ complete    │     │              │
└─────────────┘     └──────────────┘     └─────────────┘     └──────────────┘
```

---

## 💡 Pro Tips

1. **Always triage before acting** - Understand the task first
2. **Flag high-priority items** - Handle urgent tasks first
3. **Log every completion** - Keep activity_log.md updated
4. **Update dashboard after each task** - Keep UI fresh

---

<div align="center">

**AI Employee Skills v0.1** | Bronze Tier

</div>
