# Skill: Create Plan

## Purpose
Create a structured action plan after an email or task has been triaged. Breaks down complex tasks into actionable steps.

## When to Use This Skill
When asked to: "create a plan", "make a plan", "plan this out", "what are the steps"

## Input
- Triaged .md file from Needs_Action/ folder
- Business_Goals.md for business context
- Company_Handbook.md for rules

## Steps To Follow
1. Read the triaged file from Needs_Action/
2. Read Business_Goals.md for business context
3. Read Company_Handbook.md for rules
4. Create a file in Plans/ named: `PLAN_[original_name]_[YYYY-MM-DD].md`
5. Write a structured plan with checkboxes
6. Call log-action skill after

## Output - Write to Plans/PLAN_[name]_[date].md:

```markdown
---
created: [timestamp]
source_file: [filename]
status: in_progress
---

# Plan: [Task Name]

## Objective
[One sentence what needs to happen]

## Steps
- [ ] Step 1: [action]
- [ ] Step 2: [action]
- [ ] Step 3: [action]

## Approval Needed?
[YES or NO - and what needs approval]

## Rules From Handbook
[Relevant rules that apply to this task]
```

## Rules
- Max 5 steps in the plan
- Always check if approval is needed (payments >$500, sensitive actions)
- Never plan payment actions without an approval step
- Call log-action skill when done creating the plan
- Use clear, actionable language for each step
- Reference specific handbook rules when applicable

## Approval Triggers
| Situation | Approval Required |
|-----------|------------------|
| Payment > $500 | YES - human approval |
| Payment $100-$500 | YES - log and notify |
| Payment < $100 | NO - auto-process |
| External communication | NO - but follow tone rules |
| Credential access | YES - never share in plain text |

## Example Plan Output

```markdown
---
created: 2026-03-01T10:30:00
source_file: FILE_invoice_payment.txt
status: in_progress
---

# Plan: Process Invoice Payment

## Objective
Review and process invoice INV-2026-001 from ABC Corp

## Steps
- [ ] Step 1: Verify invoice amount and details
- [ ] Step 2: Check if approval is required (>$500)
- [ ] Step 3: Create approval request if needed
- [ ] Step 4: Process payment after approval
- [ ] Step 5: Move to Accounting/ and log action

## Approval Needed?
YES - Payment amount must be verified; if >$500 requires human approval per Company Handbook

## Rules From Handbook
- Payment > $500: Require human approval
- Payment $100-$500: Log and notify
- All transactions must be categorized within 24 hours
```
