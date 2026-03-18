# Skill: Triage Email

## Purpose
Process and categorize incoming emails. Draft replies and suggest actions.

## When to Use This Skill
When asked to: "triage email", "process email", "handle inbox", "reply to email"

## Input
- Email .md file from Needs_Action/ folder
- Email has frontmatter: type, from, subject, received, priority

## Steps Claude Must Follow
1. Read the email file from Needs_Action/
2. Extract: sender, subject, content, priority
3. Categorize the email:
   - Invoice/Payment → Finance
   - Question → Reply needed
   - FYI → Archive
   - Spam → Delete
4. Draft a reply if needed (polite, professional tone)
5. Update the email file with triage notes
6. Suggest next action

## Output Format
Add this section to the email file:

```markdown
## Triage Notes
- **Category:** [finance/reply/archive/spam]
- **Triage Date:** [timestamp]
- **Action Required:** [what needs to be done]
- **Draft Reply:** [if applicable]

[Draft reply text here if reply needed]
```

## Email Reply Templates

### Invoice/Payment
```
Dear [Sender],

Thank you for your email regarding [subject]. I'm looking into this matter and will get back to you within 24 hours with an update.

Best regards,
[Your Name]
```

### General Inquiry
```
Dear [Sender],

Thank you for reaching out. I appreciate your message and will respond with the information you need shortly.

Best regards,
[Your Name]
```

## Rules
- Always be polite and professional
- Never commit to specific dates without approval
- Flag payments over $500 for approval
- Keep replies concise
- Save draft in the email file before any action
