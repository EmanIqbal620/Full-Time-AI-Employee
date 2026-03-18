# Skill: Read Inbox

## Purpose
Read and summarize all pending items in the Needs_Action/ folder.

## When to Use This Skill
When asked to: "check inbox", "read inbox", "what needs to be done", "list pending tasks"

## Input
- ~/AI_Employee_Vault/Needs_Action/ folder

## Steps Claude Must Follow
1. List all .md files in Needs_Action/ folder
2. For each file, read the frontmatter (type, priority, subject, from, etc.)
3. Create a summary table of all pending items
4. Identify any HIGH or URGENT priority items
5. Report back to user with organized summary

## Output Format
Report back to user like this:

```
## Inbox Summary

### Pending Items (COUNT)
| Type | Subject | Priority | From |
|------|---------|----------|------|
| email | [subject] | high/normal | [from] |
| file_drop | [filename] | normal | - |

### Urgent Items
[List any HIGH or URGENT priority items]

### Recommended Action Order
1. [First item to process]
2. [Second item to process]
...
```

## Rules
- Always check for priority field in frontmatter
- Sort by priority (HIGH first, then NORMAL)
- Include file type and key metadata
- Be concise but informative
