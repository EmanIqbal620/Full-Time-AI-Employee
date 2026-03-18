# Skill: Update Dashboard

## Purpose
Refresh the AI Employee Dashboard with current status from all folders.

## When to Use This Skill
When asked to: "update dashboard", "refresh dashboard", "update status", after any task is completed

## Input
- ~/AI_Employee_Vault/Needs_Action/ folder (count pending files)
- ~/AI_Employee_Vault/Done/ folder (count completed files)
- ~/AI_Employee_Vault/Logs/activity_log.md (last 5 entries)

## Steps Claude Must Follow
1. Count all .md files in Needs_Action/ = Active Tasks number
2. Count all .md files in Done/ that were modified today = Completed Today number
3. List all file names currently in Needs_Action/ with their type and subject
4. Read last 5 lines from Logs/activity_log.md for Recent Activity
5. Check if any file in Needs_Action/ has priority: high or URGENT = put in Alerts
6. Get current date and time
7. Completely overwrite Dashboard.md with the updated content

## Output — Overwrite Dashboard.md with exactly this format:
```markdown
---
last_updated: [CURRENT TIMESTAMP]
---

# AI Employee Dashboard

## Status
- Active Tasks: [COUNT]
- Completed Today: [COUNT]
- Pending Approvals: 0

## Pending Items
[List each .md file in Needs_Action/ like this:]
- [TYPE] | [subject or filename] | Priority: [HIGH/NORMAL]

## Recent Activity
[Last 5 entries from activity_log.md]

## Alerts
[Any HIGH or URGENT items, or write: None]

---
_Dashboard last updated by AI Employee_
```

## Rules
- Always update last_updated timestamp
- If Needs_Action is empty write: All clear - no pending items
- Never delete this file, always overwrite it completely
- Keep it clean and readable
