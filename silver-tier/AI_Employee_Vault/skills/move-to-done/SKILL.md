# Skill: Move to Done

## Purpose
Mark a task as fully complete. Add completion notes to the file, move it from Needs_Action/ to Done/, and log the action.

## When to Use This Skill
When asked to: "mark as done", "complete this task", "move to done", "task is finished"

## Input
- The specific .md filename to mark as done
- What action was taken (provided by user or inferred)

## Steps Claude Must Follow
1. Read the target file from ~/AI_Employee_Vault/Needs_Action/
2. Append the completion section to the file (see format below)
3. Move the file from ~/AI_Employee_Vault/Needs_Action/ to ~/AI_Employee_Vault/Done/
4. Append one log entry to ~/AI_Employee_Vault/Logs/activity_log.md
5. Confirm the file is now in Done/ folder
6. Tell the user: Task [filename] has been marked complete and moved to Done/

## Completion Section to Append to File Before Moving:
```markdown
---
## Task Completed
- **Completed At:** [current timestamp]
- **Action Taken:** [what was done - provided by user or inferred]
- **Outcome:** [result of the action]
- **Status:** DONE
---
```

## Log Entry to Append to Logs/activity_log.md:
```
[TIMESTAMP] | COMPLETED | [filename] | [action taken]
```

## Rules
- ONLY move files when the task is 100% finished
- NEVER move a file that still needs human approval
- NEVER delete any file - always move to Done/
- Always write the log entry AFTER moving the file
- After completing, remind user to run update-dashboard skill
