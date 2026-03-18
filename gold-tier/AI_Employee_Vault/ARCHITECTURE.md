# 🏗️ AI Employee Vault - Architecture

> System architecture and component diagrams for Gold Tier implementation

---

## 📊 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           AI Employee Vault                                  │
│                    /mnt/d/hackathons/hackathon-0/gold-tier/                  │
└─────────────────────────────────────────────────────────────────────────────┘
                                      │
         ┌────────────────────────────┼────────────────────────────┐
         │                            │                            │
         ▼                            ▼                            ▼
┌─────────────────┐        ┌─────────────────┐        ┌─────────────────┐
│  Watcher        │        │  Skills         │        │  MCP Servers    │
│  Scripts        │        │  Framework      │        │                 │
│                 │        │                 │        │                 │
│  • ralph_loop   │        │  • ceo-briefing │        │  • odoo-mcp     │
│  • ceo_briefing │        │  • post-twitter │        │                 │
│  • watchdog     │        │  • post-facebook│        │                 │
│  • audit_logger │        │  • odoo-invoice │        │                 │
│  • social_poster│        │  • ralph-loop   │        │                 │
│                 │        │  • error-recovery│       │                 │
│                 │        │  • audit-log    │        │                 │
└─────────────────┘        └─────────────────┘        └─────────────────┘
         │                            │                            │
         │                            │                            │
         ▼                            ▼                            ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                              File System                                     │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌───────────┐ │
│  │ Needs_     │ │ Pending_   │ │ Approved/  │ │ Done/      │ │ Logs/     │ │
│  │ Action/    │ │ Approval/  │ │            │ │            │ │ audit/    │ │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘ └───────────┘ │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌───────────┐ │
│  │ Briefings/ │ │ Accounting/│ │ Plans/     │ │ Inbox/     │ │ Templates/│ │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘ └───────────┘ │
└─────────────────────────────────────────────────────────────────────────────┘
                                      │
         ┌────────────────────────────┼────────────────────────────┐
         │                            │                            │
         ▼                            ▼                            ▼
┌─────────────────┐        ┌─────────────────┐        ┌─────────────────┐
│  External APIs  │        │  Dashboard      │        │  User           │
│                 │        │                 │        │  Interface      │
│  • Odoo JSON-RPC│        │  Dashboard.md   │        │                 │
│  • Twitter API  │        │  (Real-time     │        │  • CLI          │
│  • Facebook API │        │   status)       │        │  • MCP Client   │
│                 │        │                 │        │                 │
└─────────────────┘        └─────────────────┘        └─────────────────┘
```

---

## 🔄 Data Flow Architecture

### 1. Task Processing Flow (Ralph Loop)

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│  Needs_      │────►│  ralph_loop  │────►│  create-plan │
│  Action/     │     │  (reads)     │     │  (creates)   │
└──────────────┘     └──────────────┘     └──────────────┘
                                                  │
                                                  ▼
                                         ┌──────────────┐
                                         │  Plans/      │
                                         │  PLAN_*.md   │
                                         └──────────────┘
                                                  │
                                                  ▼
     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
     │  Logs/       │◄────│  log-action  │◄────│  move-to-    │
     │  activity_   │     │  (records)   │     │  done        │
     │  log.md      │     │              │     │  (moves)     │
     └──────────────┘     └──────────────┘     └──────────────┘
                                                       │
                                                       ▼
                                              ┌──────────────┐
                                              │  Done/       │
                                              │  (completed) │
                                              └──────────────┘
```

### 2. CEO Briefing Generation Flow

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│  Business_   │────►│  ceo_briefing│────►│  Parse       │
│  Goals.md    │     │  (reads)     │     │  Metrics     │
└──────────────┘     └──────────────┘     └──────────────┘
                            │
                            │     ┌──────────────┐
                            │────►│  Logs/       │
                            │     │  activity_   │
                            │     │  log.md      │
                            │     └──────────────┘
                            │
                            │     ┌──────────────┐
                            │────►│  Accounting/ │
                            │     │  (invoices)  │
                            │     └──────────────┘
                            │
                            │     ┌──────────────┐
                            │────►│  Needs_      │
                                  │  Action/     │
                                  └──────────────┘
                            │
                            ▼
                   ┌──────────────────┐
                   │  Briefings/      │
                   │  YYYYMMDD_       │
                   │  Monday_Briefing │
                   └──────────────────┘
```

### 3. Social Media Posting Flow

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│  skills/     │────►│  Pending_    │────►│  User        │
│  post-twitter│     │  Approval/   │     │  Review      │
│  /SKILL.md   │     │  (draft)     │     │              │
└──────────────┘     └──────────────┘     └──────────────┘
                                                  │
                                                  │ User moves to
                                                  ▼
                                         ┌──────────────┐
                                         │  Approved/   │
                                         │  (ready)     │
                                         └──────────────┘
                                                  │
                                                  │ social_poster.py
                                                  ▼
     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
     │  Done/       │◄────│  Twitter/    │◄────│  API         │
     │  (posted)    │     │  Facebook    │     │  Post        │
     └──────────────┘     └──────────────┘     └──────────────┘
```

### 4. Odoo MCP Integration Flow

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│  AI          │────►│  MCP Client  │────►│  odoo-mcp/   │
│  Employee    │     │  (protocol)  │     │  index.js    │
└──────────────┘     └──────────────┘     └──────────────┘
                                                  │
                                                  │ JSON-RPC
                                                  ▼
                                         ┌──────────────┐
                                         │  Odoo        │
                                         │  Server      │
                                         │              │
                                         │  • Create    │
                                         │    Invoice   │
                                         │  • Get       │
                                         │    Revenue   │
                                         │  • Register  │
                                         │    Payment   │
                                         └──────────────┘
```

---

## 🔧 Component Details

### Watcher Scripts

```
watcher_scripts/
│
├── ralph_loop.py
│   ├── Purpose: Autonomous task processor
│   ├── Input: Needs_Action/*.md
│   ├── Output: Done/*.md, Plans/*.md
│   └── Trigger: Continuous loop (30s interval)
│
├── ceo_briefing.py
│   ├── Purpose: Executive briefing generator
│   ├── Input: Business_Goals.md, Logs/, Accounting/
│   ├── Output: Briefings/YYYYMMDD_Briefing.md
│   └── Trigger: Manual or scheduled (Monday)
│
├── watchdog.py
│   ├── Purpose: Process monitor
│   ├── Input: PID files, process status
│   ├── Output: Logs/watchdog.log
│   └── Trigger: Continuous loop (30s interval)
│
├── audit_logger.py
│   ├── Purpose: Compliance audit generator
│   ├── Input: Logs/activity_log.md
│   ├── Output: Logs/audit/YYYYMMDD_audit.json
│   └── Trigger: Manual or scheduled
│
└── social_poster.py
    ├── Purpose: Social media publisher
    ├── Input: Approved/*.md
    ├── Output: Done/*.md, API posts
    └── Trigger: Manual or scheduled
```

### Skills Framework

```
skills/
│
├── ceo-briefing/SKILL.md
│   └── Generates executive summaries
│
├── post-facebook/SKILL.md
│   └── Creates Facebook posts
│
├── post-twitter/SKILL.md
│   └── Creates Twitter/X posts
│
├── odoo-invoice/SKILL.md
│   └── Processes Odoo invoices
│
├── ralph-loop/SKILL.md
│   └── Autonomous processing
│
├── error-recovery/SKILL.md
│   └── Error handling & recovery
│
└── audit-log/SKILL.md
    └── Audit report generation
```

### MCP Servers

```
mcp-servers/
│
└── odoo-mcp/
    ├── index.js         # Main MCP server
    ├── package.json     # Node.js dependencies
    │
    └── Tools:
        ├── create_invoice
        ├── list_invoices
        ├── get_invoice
        ├── get_revenue
        ├── create_customer
        ├── validate_invoice
        └── register_payment
```

---

## 📁 File Structure

```
AI_Employee_Vault/
│
├── 📄 README.md                    # Setup guide
├── 📄 ARCHITECTURE.md              # This file
├── 📄 SKILLS_LIBRARY.md            # Skills documentation
├── 📄 Dashboard.md                 # Real-time status
├── 📄 Business_Goals.md            # Business objectives
├── 📄 Company_Handbook.md          # Company guidelines
├── 📄 SECURITY.md                  # Security guidelines
│
├── 📁 watcher_scripts/
│   ├── 📄 ralph_loop.py           # TASK 2 ✅
│   ├── 📄 ceo_briefing.py         # TASK 2 ✅
│   ├── 📄 watchdog.py             # TASK 2 ✅
│   ├── 📄 audit_logger.py         # TASK 2 ✅
│   ├── 📄 social_poster.py        # TASK 2 ✅
│   └── 📄 (existing watchers...)
│
├── 📁 mcp-servers/
│   └── 📁 odoo-mcp/
│       ├── 📄 index.js            # TASK 3 ✅
│       └── 📄 package.json        # TASK 3 ✅
│
├── 📁 skills/
│   ├── 📁 ceo-briefing/           # TASK 1 ✅
│   ├── 📁 post-facebook/          # TASK 1 ✅
│   ├── 📁 post-twitter/           # TASK 1 ✅
│   ├── 📁 odoo-invoice/           # TASK 1 ✅
│   ├── 📁 ralph-loop/             # TASK 1 ✅
│   ├── 📁 error-recovery/         # TASK 1 ✅
│   ├── 📁 audit-log/              # TASK 1 ✅
│   └── 📁 (existing skills...)
│
├── 📁 Briefings/
│   ├── 📄 TEMPLATE_Monday_Briefing.md  # TASK 4 ✅
│   └── 📄 (generated briefings...)
│
├── 📁 Accounting/
│   ├── 📄 TEMPLATE_Transaction.md      # TASK 4 ✅
│   └── 📄 (transactions...)
│
├── 📁 Plans/
│   ├── 📄 TEMPLATE_Plan.md             # TASK 4 ✅
│   └── 📄 (plans...)
│
├── 📁 Logs/
│   ├── 📄 activity_log.md
│   ├── 📄 watchdog.log
│   └── 📁 audit/
│       └── 📄 (audit reports...)
│
├── 📁 Approved/
│   └── 📄 (approved posts...)
│
├── 📁 Done/
│   └── 📄 (completed items...)
│
├── 📁 Needs_Action/
│   └── 📄 (pending items...)
│
├── 📁 Pending_Approval/
│   └── 📄 (approval requests...)
│
├── 📁 Inbox/
│   └── 📄 (incoming items...)
│
└── 📁 templates/
    └── 📄 (templates...)
```

---

## 🔐 Security Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Security Layers                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  Layer 1: Environment Variables                          │   │
│  │  • API keys in .env (never committed)                   │   │
│  │  • ODOO_PASS, TWITTER_*, FACEBOOK_*                     │   │
│  └─────────────────────────────────────────────────────────┘   │
│                          │                                      │
│                          ▼                                      │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  Layer 2: File Permissions                               │   │
│  │  • watcher_scripts/*.py: executable (755)               │   │
│  │  • .env: read-only (600)                                │   │
│  │  • Logs/: restricted access                             │   │
│  └─────────────────────────────────────────────────────────┘   │
│                          │                                      │
│                          ▼                                      │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  Layer 3: Approval Workflow                              │   │
│  │  • Social posts: Pending_Approval → Approved → Done     │   │
│  │  • Invoices >$500: require approval                     │   │
│  │  • All actions logged                                   │   │
│  └─────────────────────────────────────────────────────────┘   │
│                          │                                      │
│                          ▼                                      │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  Layer 4: Audit Trail                                    │   │
│  │  • Logs/activity_log.md: all actions                    │   │
│  │  • Logs/audit/*.json: compliance reports                │   │
│  │  • Error logging and recovery                           │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🔄 Process Lifecycle

```
┌─────────────────────────────────────────────────────────────────────┐
│                     Task/Item Lifecycle                              │
└─────────────────────────────────────────────────────────────────────┘

    ┌──────────┐
    │  Inbox/  │  Incoming items (email, files, etc.)
    └────┬─────┘
         │ triage-email skill
         ▼
    ┌──────────────┐
    │  Needs_      │  Pending action items
    │  Action/     │
    └────┬─────────┘
         │ ralph_loop.py
         ▼
    ┌──────────────┐
    │  Plans/      │  Action plans created
    │  PLAN_*.md   │
    └────┬─────────┘
         │ Processing
         ▼
    ┌──────────────┐     ┌──────────────┐
    │  Pending_    │────►│  Approved/   │  (if approval needed)
    │  Approval/   │     │              │
    └──────────────┘     └──────┬───────┘
                                │
                                ▼
    ┌──────────────┐     ┌──────────────┐
    │  Logs/       │◄────│  Done/       │
    │  activity_   │     │  (completed) │
    │  log.md      │     │              │
    └──────────────┘     └──────────────┘
```

---

## 📊 State Management

```
┌─────────────────────────────────────────────────────────────────┐
│                    System State Files                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Dashboard.md                                                    │
│  ├── Pending Tasks count                                        │
│  ├── Inbox Items count                                          │
│  ├── Pending Approvals count                                    │
│  ├── Completed Today count                                      │
│  ├── Recent Activity list                                       │
│  └── Alerts section                                             │
│                                                                  │
│  Logs/activity_log.md                                           │
│  ├── Timestamp | Action | File | Details                        │
│  └── Append-only audit trail                                    │
│                                                                  │
│  Logs/ralph-loop-status.md                                      │
│  ├── Current status (running/stopped/error)                     │
│  ├── Cycles completed                                           │
│  └── Last cycle timestamp                                       │
│                                                                  │
│  watcher_scripts/.pids/*.pid                                    │
│  ├── filesystem_watcher.pid                                     │
│  ├── gmail_watcher.pid                                          │
│  └── Process IDs for watchdog monitoring                        │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🚦 Error Handling Flow

```
┌──────────────┐
│  Error       │
│  Occurs      │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│  error-      │
│  recovery    │
│  skill       │
└──────┬───────┘
       │
       ├─────────────────┬─────────────────┬─────────────────┐
       │                 │                 │                 │
       ▼                 ▼                 ▼                 ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│  RETRYABLE   │ │  APPROVAL_   │ │  DATA_       │ │  SYSTEM_     │
│  Retry up to │ │  NEEDED      │ │  MISSING     │ │  ERROR       │
│  3 times     │ │  Create      │ │  Request     │ │  Log &       │
│              │ │  approval    │ │  input       │ │  escalate    │
└──────┬───────┘ └──────┬───────┘ └──────┬───────┘ └──────┬───────┘
       │                │                │                │
       ▼                ▼                ▼                ▼
┌──────────────────────────────────────────────────────────────────┐
│                    Logs/error_log.md                              │
│  ├── Error ID, Timestamp, Category                               │
│  ├── Recovery steps taken                                        │
│  └── Resolution status                                           │
└──────────────────────────────────────────────────────────────────┘
```

---

<div align="center">

**AI Employee Vault - Gold Tier Architecture** | v0.2

Last Updated: 2026-03-09

</div>
