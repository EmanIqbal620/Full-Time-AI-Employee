# Skill: Ralph Loop

## Purpose
Autonomous loop agent that continuously monitors, processes, and acts on pending items without constant human direction.

## When To Use
When asked to: "start ralph loop", "run autonomously", "process everything", "handle pending items", or for unattended operation.

## Overview
Ralph Loop is an autonomous agent that:
1. Continuously monitors Needs_Action/ and Inbox/
2. Triage and processes items automatically
3. Creates plans for complex tasks
4. Routes approvals when needed
5. Logs all actions
6. Updates dashboard after each action
7. Repeats until stopped or inbox empty

## Steps To Follow

### Loop Cycle
```
┌─────────────────┐
│  Start Loop     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  read-inbox     │◄───────┐
│  Check pending  │        │
└────────┬────────┘        │
         │                 │
         ▼                 │
    ┌────┴────┐           │
    │ Items?  │──No──►────┤
    └────┬────┘           │ Wait/Sleep │
         │ Yes            │
         ▼                │
┌─────────────────┐       │
│  triage-email   │       │
│  Categorize     │       │
└────────┬────────┘       │
         │                 │
         ▼                 │
    ┌────┴────┐           │
    │Approval │──Yes──►───┤
    │ Needed? │           │ create-approval │
    └────┬────┘           │
         │ No             │
         ▼                │
┌─────────────────┐       │
│  Execute Task   │       │
│  (use skill)    │       │
└────────┬────────┘       │
         │                 │
         ▼                 │
┌─────────────────┐       │
│  log-action     │       │
└────────┬────────┘       │
         │                 │
         ▼                 │
┌─────────────────┐       │
│ update-dashboard│       │
└────────┬────────┘       │
         │                 │
         └─────────────────┘
```

### Execution Rules
1. **Priority Order**: Process High → Medium → Low priority items
2. **Approval Threshold**: Auto-process items under $500, flag above
3. **Loop Interval**: Wait 30 seconds between cycles if items remain
4. **Sleep Mode**: If inbox empty, wait 5 minutes before checking again
5. **Stop Conditions**: 
   - User explicitly stops loop
   - Maximum cycles reached (default 100)
   - Error threshold exceeded (default 5 errors)

## Output Format
Create Ralph Loop status file: Logs/ralph-loop-status.md

```markdown
---
type: ralph_loop_status
started: YYYY-MM-DDTHH:MM:SS
last_cycle: YYYY-MM-DDTHH:MM:SS
cycles_completed: [number]
status: [running/stopped/error]
---

# Ralph Loop Status

## Session Summary
- **Started:** [timestamp]
- **Last Cycle:** [timestamp]
- **Cycles Completed:** [number]
- **Status:** [running/stopped/error]

## Processed This Session
| Time | Item | Action | Result |
|------|------|--------|--------|
| HH:MM | [item] | [action] | ✅/❌ |

## Pending Approvals
[List items waiting for approval]

## Errors Encountered
[List any errors with context]

## Next Action
[What the loop will do next]

---
*Autonomous Agent Active*
```

## Safety Rules
- **Never** process payments >$500 without approval
- **Never** send external communications without approval (unless pre-approved templates)
- **Always** log every action
- **Always** respect approval workflow
- **Stop** if 5 consecutive errors occur
- **Alert** user for any high-priority item

## Configuration
| Setting | Default | Description |
|---------|---------|-------------|
| loop_interval | 30s | Time between cycles |
| sleep_interval | 5min | Time to wait if inbox empty |
| max_cycles | 100 | Maximum cycles before auto-stop |
| error_threshold | 5 | Errors before stopping |
| approval_threshold | $500 | Amount requiring approval |

## Integration with Other Skills
- read-inbox - Check pending items
- triage-email - Categorize and prioritize
- create-approval - Route items needing approval
- All task-specific skills - Execute based on item type
- log-action - Record every action
- update-dashboard - Refresh status after each cycle
- error-recovery - Handle failures

## Example Usage
"Start Ralph Loop" → Begins autonomous processing, logs to Logs/ralph-loop-status.md
