# Skill: Log Action

## Purpose
Log completed actions to the activity log for audit trail and tracking purposes.

## When to Use This Skill
When asked to: "log this action", "record this", or **automatically after completing any other skill**

## Input
- Action taken (description of what was done)
- File name or task identifier
- Outcome or result

## Steps To Follow
1. Get current timestamp
2. Identify the action type and outcome
3. Append entry to Logs/activity_log.md
4. Confirm the log entry was created

## Output - Append to Logs/activity_log.md:

```
[TIMESTAMP] | [ACTION_TYPE] | [filename] | [details]
```

## Action Types

| Type | When to Use |
|------|-------------|
| TRIAGED | After triage-email skill |
| REPLIED | After sending/drafting reply |
| PLAN_CREATED | After create-plan skill |
| APPROVAL_REQUESTED | After create-approval skill |
| APPROVAL_CHECKED | After check-approvals skill |
| POST_DRAFTED | After post-linkedin skill |
| TASK_COMPLETED | After move-to-done skill |
| DASHBOARD_UPDATED | After update-dashboard skill |
| FILE_PROCESSED | After processing any file |
| DECISION_MADE | After user makes a decision |

## Log Entry Format

```
[TIMESTAMP] | [ACTION_TYPE] | [filename] | [details]
```

### Examples

```
2026-03-01T10:30:00 | TRIAGED | FILE_invoice_payment.md | Categorized as finance, priority high
2026-03-01T10:35:00 | PLAN_CREATED | PLAN_invoice_2026-03-01.md | 5-step plan created for invoice processing
2026-03-01T10:40:00 | APPROVAL_REQUESTED | APPROVAL_REQUEST_invoice_INV-2026-001.md | Payment >$500 requires approval
2026-03-01T11:00:00 | APPROVAL_CHECKED | Pending_Approval/ | 2 pending items reviewed
2026-03-01T11:15:00 | DECISION_MADE | APPROVAL_REQUEST_invoice_INV-2026-001.md | Approved by user
2026-03-01T11:20:00 | TASK_COMPLETED | FILE_invoice_payment.md | Moved to Done/
2026-03-01T11:25:00 | DASHBOARD_UPDATED | Dashboard.md | Status refreshed
```

## Rules
- Always log after completing any skill
- Use consistent timestamp format: YYYY-MM-DDTHH:MM:SS
- Be concise but informative in details
- Include relevant metadata (amounts, priorities, decisions)
- Never skip logging - audit trail is critical
- Append to existing file, never overwrite

## Activity Log Structure

```markdown
# Activity Log

## Format
[TIMESTAMP] | [ACTION] | [filename] | [details]

## Entries
[All log entries in chronological order]
```

## Integration with Other Skills

| Skill | Logs When |
|-------|-----------|
| read-inbox | After summarizing inbox |
| triage-email | After categorizing email |
| create-plan | After creating plan file |
| draft-reply | After drafting reply |
| create-approval | After creating approval request |
| check-approvals | After checking pending approvals |
| post-linkedin | After drafting LinkedIn post |
| move-to-done | After marking task complete |
| update-dashboard | After refreshing dashboard |

## Example Usage

**After create-plan skill:**
```
Call log-action with:
- Action type: PLAN_CREATED
- Filename: PLAN_invoice_2026-03-01.md
- Details: 5-step plan created for invoice INV-2026-001 processing
```

**After create-approval skill:**
```
Call log-action with:
- Action type: APPROVAL_REQUESTED
- Filename: APPROVAL_REQUEST_invoice_INV-2026-001_20260301.md
- Details: Payment $750 exceeds $500 threshold, awaiting human approval
```
