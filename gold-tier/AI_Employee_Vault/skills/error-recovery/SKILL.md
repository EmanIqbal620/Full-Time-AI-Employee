# Skill: Error Recovery

## Purpose
Handle, recover from, and document errors that occur during skill execution or system operations.

## When To Use
When: an error occurs, a skill fails, an operation times out, or recovery is needed after a failure.

## Error Categories

| Category | Description | Recovery Approach |
|----------|-------------|-------------------|
| RETRYABLE | Temporary failure, can retry | Retry up to 3 times |
| APPROVAL_NEEDED | Requires human decision | Create approval request |
| DATA_MISSING | Required data not found | Request user input |
| PERMISSION_DENIED | Access denied | Alert user, skip |
| SYSTEM_ERROR | Internal system failure | Log and escalate |
| TIMEOUT | Operation timed out | Retry or split task |

## Steps To Follow

### 1. Capture Error Details
```
- Error message
- Stack trace (if available)
- Skill/action that failed
- Timestamp
- Context (what was being done)
```

### 2. Categorize Error
Determine error category from table above.

### 3. Apply Recovery Strategy

#### RETRYABLE Errors
```
Attempt 1: Retry immediately
Attempt 2: Wait 5 seconds, retry
Attempt 3: Wait 30 seconds, retry
After 3 failures: Escalate to user
```

#### APPROVAL_NEEDED Errors
```
1. Create approval request with error context
2. Save to Pending_Approval/
3. Notify user
4. Wait for decision
```

#### DATA_MISSING Errors
```
1. Document what data is missing
2. Check alternative sources
3. If still missing, create request for user
4. Save to Needs_Action/
```

#### PERMISSION_DENIED Errors
```
1. Log the permission issue
2. Skip the operation
3. Alert user about permission needed
4. Continue with other tasks
```

#### SYSTEM_ERROR
```
1. Log full error details
2. Stop affected operation
3. Alert user immediately
4. Suggest manual intervention
```

#### TIMEOUT Errors
```
1. Check if partial work was done
2. Retry with smaller batch/scope
3. If still timing out, flag for manual review
```

### 4. Log Error
Append to Logs/error_log.md:

```markdown
## [Error ID: ERR-YYYYMMDD-NNN]

**Timestamp:** YYYY-MM-DDTHH:MM:SS
**Skill:** [skill name]
**Category:** [error category]
**Message:** [error message]
**Context:** [what was being done]
**Recovery Applied:** [what was tried]
**Result:** [resolved/pending/escalated]
**User Notified:** [yes/no]

---
```

### 5. Notify User (if required)
For SYSTEM_ERROR, repeated RETRYABLE failures, or PERMISSION_DENIED:
- Create alert in Needs_Action/
- Include full error context
- Suggest manual action needed

## Output Format

### Error Log Entry
Save to Logs/error_log.md:

```markdown
# Error Log

## Recent Errors

### [Error ID: ERR-YYYYMMDD-NNN]
| Field | Value |
|-------|-------|
| Timestamp | YYYY-MM-DDTHH:MM:SS |
| Skill | [skill name] |
| Category | [category] |
| Status | [resolved/pending/escalated] |

**Error Message:**
[Full error message]

**Context:**
[What was being attempted]

**Recovery Steps Taken:**
1. [Step 1]
2. [Step 2]

**Resolution:**
[How it was resolved or next steps]

---
```

### Recovery Report
For significant errors, create Needs_Action/error-recovery-YYYYMMDD-NNN.md:

```markdown
---
type: error_recovery
error_id: ERR-YYYYMMDD-NNN
severity: [low/medium/high/critical]
status: [resolved/pending/escalated]
---

# Error Recovery Report

## Summary
[Brief description of what went wrong]

## Impact
[What was affected]

## Actions Taken
[List of recovery steps attempted]

## Current Status
[Current state]

## User Action Needed
[What the user needs to do, if anything]

---
```

## Rules
- Always log errors, even if recovered
- Never silently fail - document everything
- Retry maximum 3 times before escalating
- Alert user for high/critical severity errors
- Preserve error context for debugging
- Continue processing other tasks when possible
- Update dashboard with error status

## Severity Levels

| Level | When to Use | User Alert |
|-------|-------------|------------|
| Low | Minor issue, auto-resolved | No |
| Medium | Required retry, now resolved | No |
| High | Failed after retries, needs review | Yes |
| Critical | System failure, data at risk | Yes, immediate |

## Integration with Other Skills
- log-action - Record error occurrence
- create-approval - For errors requiring decisions
- read-inbox - Check for error-related items
- update-dashboard - Add error to alerts section
- ceo-briefing - Include critical errors in briefings

## Example Usage
After any skill fails:
1. Call error-recovery with error details
2. Follow recovery strategy based on category
3. Log to Logs/error_log.md
4. Alert user if severity is high or critical
