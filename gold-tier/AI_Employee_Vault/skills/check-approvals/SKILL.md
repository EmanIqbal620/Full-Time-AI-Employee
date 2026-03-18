# Skill: Check Approvals

## Purpose
Process items that have been approved by moving them from Approved/ to Done/ and executing the specified actions.

## When to Use This Skill
When asked to: "check approvals", "process approved items", "handle approved actions"

## Trigger
Run after human has reviewed Pending_Approval/ and moved items to Approved/

## Steps To Follow
1. List all files in Approved/ folder
2. For each file:
   a. Read the file to get action_type and details
   b. Execute based on action_type:
      - `draft_reply` → Note that email-mcp will send it
      - `linkedin_post` → Note that linkedin_poster.py will post it
      - `approval_request` → Execute the specified action
   c. Move file from Approved/ to Done/
   d. Write log entry
3. Update Dashboard.md
4. Call log-action skill after each action

## Action Types and Execution

| Action Type | Execution |
|-------------|-----------|
| `draft_reply` | Email will be sent via email-mcp |
| `linkedin_post` | Post will be published via linkedin_poster.py |
| `approval_request` | Execute the approved action (payment, delete, etc.) |
| `payment_approval` | Process payment via accounting system |
| `delete_request` | Delete specified file(s) |

## What To Say After Processing

Tell user exactly:
- How many items were approved
- What action was taken for each
- Any items that need manual attention

Example output:
```
## Approval Processing Complete

### Processed (3 items)
1. DRAFT_REPLY_invoice_20260301.md → Email reply sent to vendor
2. APPROVAL_REQUEST_payment_001.md → Payment of $75 processed
3. LINKEDIN_post_q1_update.md → Post scheduled for publication

### Moved to Done/
All 3 items have been moved to Done/ folder

### Manual Attention Needed
None
```

## Rules
- Only process files in Approved/ not Pending_Approval/
- Always move to Done/ after processing
- Always log every action
- If action fails - move back to Pending_Approval/ with error note added
- Never skip logging - audit trail is critical
- Process files in order received (oldest first)

## Error Handling

If an action fails:
1. Add error note to the file
2. Move file back to Pending_Approval/
3. Log the failure
4. Inform user of the specific error

Example error note:
```markdown
## Processing Error
- **Date:** [timestamp]
- **Error:** [description of what failed]
- **Action:** Moved back to Pending_Approval/ for review
```

## Integration with Other Systems

| System | Purpose |
|--------|---------|
| email-mcp | Send approved email replies |
| linkedin_poster.py | Publish approved LinkedIn posts |
| accounting system | Process approved payments |
| filesystem | Delete approved files |

## Example Processing Flow

```
1. User moves DRAFT_REPLY_001.md from Pending_Approval/ to Approved/
2. User says: "process approved items"
3. check-approvals skill:
   - Reads DRAFT_REPLY_001.md
   - Identifies action_type: draft_reply
   - Notes: "Email will be sent via email-mcp"
   - Moves file to Done/
   - Logs action
4. Reports: "1 item processed - email reply sent"
```
