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
| 📊 **ceo-briefing** | Executive summaries | "Prepare CEO briefing" |
| 📝 **create-plan** | Create action plans | "Plan this task" |
| ✅ **create-approval** | Route for approval | "Needs approval" |
| 🔍 **check-approvals** | Check pending approvals | "What needs approval?" |
| ✍️ **draft-reply** | Draft email replies | "Reply to this" |
| 📞 **log-action** | Log actions for audit | Auto-called after skills |

## 📱 Social Media Skills

| Skill | Purpose | When to Use |
|-------|---------|-------------|
| 💼 **post-linkedin** | LinkedIn posts | "Post on LinkedIn" |
| 📘 **post-facebook** | Facebook posts | "Post on Facebook" |
| 🐦 **post-twitter** | Twitter/X posts | "Tweet about this" |

## 💰 Finance Skills

| Skill | Purpose | When to Use |
|-------|---------|-------------|
| 🧾 **odoo-invoice** | Odoo Accounting via MCP | "Create invoice", "Send invoice" |
| 🔍 **audit-log** | Audit reports | "Run weekly audit" |

## 🤖 Automation Skills

| Skill | Purpose | When to Use |
|-------|---------|-------------|
| 🔄 **ralph-loop** | Autonomous processing | "Start Ralph Loop" |
| ⚠️ **error-recovery** | Handle failures | Auto-called on errors |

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

## 📊 Skill: ceo-briefing

**Location:** `skills/ceo-briefing/SKILL.md`

### Purpose
Generate executive briefings summarizing business status, metrics, and action items.

### Use When
- "Prepare CEO briefing"
- "Executive summary"
- "Weekly briefing"
- Before leadership meetings

### Output
Saves to `Briefings/ceo-briefing-YYYY-MM-DD.md` with sections:
- Executive Summary
- Key Metrics (with traffic light status)
- Wins, Blockers, Decisions Needed
- Financial Snapshot

---

## 📘 Skill: post-facebook

**Location:** `skills/post-facebook/SKILL.md`

### Purpose
Create Facebook posts and route through approval.

### Use When
- "Post on Facebook"
- "Create Facebook content"
- "Social media update"

### Guidelines
| Element | Recommendation |
|---------|----------------|
| Length | 100-250 words |
| Hashtags | 3-5 tags |
| Tone | Friendly, conversational |

### Output
Saves to `Pending_Approval/facebook-post-YYYY-MM-DD.md`

---

## 🐦 Skill: post-twitter

**Location:** `skills/post-twitter/SKILL.md`

### Purpose
Create Twitter/X posts or threads and route through approval.

### Use When
- "Tweet about"
- "Post on X"
- "Twitter thread"

### Guidelines
| Element | Limit |
|---------|-------|
| Single Tweet | 280 characters |
| Hashtags | 2-4 recommended |
| Thread | 3-7 tweets optimal |

### Output
Saves to `Pending_Approval/twitter-post-YYYY-MM-DD.md`

---

## 🧾 Skill: odoo-invoice

**Location:** `skills/odoo-invoice/SKILL.md`

### Purpose
Process invoices through Odoo Accounting via MCP integration.

### Use When
- "Create invoice"
- "Send invoice"
- "Check invoice status"
- "Odoo accounting"

### Approval Thresholds
| Amount | Action |
|--------|--------|
| <$500 | Auto-send |
| $500-$1000 | Create approval |
| >$1000 | Require explicit approval |

### Output
Saves to `Accounting/invoice-YYYY-MM-DD-CLIENT.md`

---

## 🔄 Skill: ralph-loop

**Location:** `skills/ralph-loop/SKILL.md`

### Purpose
Autonomous loop that continuously monitors and processes pending items.

### Use When
- "Start Ralph Loop"
- "Run autonomously"
- "Process everything"

### Loop Behavior
| Setting | Default |
|---------|---------|
| Loop Interval | 30 seconds |
| Sleep Interval | 5 minutes (if empty) |
| Max Cycles | 100 |
| Error Threshold | 5 errors |

### Output
Status saved to `Logs/ralph-loop-status.md`

---

## ⚠️ Skill: error-recovery

**Location:** `skills/error-recovery/SKILL.md`

### Purpose
Handle, recover from, and document errors during operations.

### Error Categories
| Category | Recovery |
|----------|----------|
| RETRYABLE | Retry up to 3 times |
| APPROVAL_NEEDED | Create approval request |
| DATA_MISSING | Request user input |
| PERMISSION_DENIED | Alert user, skip |
| SYSTEM_ERROR | Log and escalate |
| TIMEOUT | Retry or split task |

### Output
Logs to `Logs/error_log.md`

---

## 🔍 Skill: audit-log

**Location:** `skills/audit-log/SKILL.md`

### Purpose
Generate comprehensive audit reports for subscriptions, expenses, and compliance.

### Use When
- "Audit subscriptions"
- "Weekly audit"
- "Monthly review"
- "Compliance check"

### Audit Schedule
| Type | Frequency |
|------|-----------|
| Subscription Review | Weekly |
| Expense Review | Weekly |
| Invoice Reconciliation | Daily |
| Full Audit | Monthly |

### Output
Saves to `Audits/audit-YYYY-MM-DD.md`

---

## 💡 Pro Tips

1. **Always triage before acting** - Understand the task first
2. **Flag high-priority items** - Handle urgent tasks first
3. **Log every completion** - Keep activity_log.md updated
4. **Update dashboard after each task** - Keep UI fresh
5. **Run weekly audits** - Catch issues early
6. **Use Ralph Loop** - For unattended processing

---

<div align="center">

**AI Employee Skills v0.2** | Gold Tier

</div>
