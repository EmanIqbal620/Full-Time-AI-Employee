# Skill: Draft Reply

## Purpose
Draft professional email replies for triaged emails that require a response (REPLY_NEEDED category).

## When to Use This Skill
When asked to: "draft a reply", "write a response", "reply to this email", "compose a response"

## Trigger Condition
Only run when triage-email skill has categorized the email as **REPLY_NEEDED**

## Input
- Original message file from Needs_Action/ folder
- Company_Handbook.md for tone and communication rules

## Steps To Follow
1. Read the original message file from Needs_Action/
2. Read Company_Handbook.md for tone rules
3. Write a professional reply under 150 words
4. Save to Pending_Approval/DRAFT_REPLY_[name]_[date].md
5. Tell user: "Draft saved - review in Pending_Approval/ and move to Approved/ to send"
6. Call log-action skill after

## Output - Write to Pending_Approval/DRAFT_REPLY_[name].md:

```markdown
---
type: draft_reply
original_file: [source filename]
to: [recipient]
subject: [subject]
created: [timestamp]
status: pending_approval
---

# Draft Reply

**To:** [recipient email]
**Subject:** Re: [original subject]

[Professional reply - under 150 words - polite and helpful]

---
## How To Approve
Move this file to Approved/ folder - email will be sent automatically

## How To Reject
Move this file to Rejected/ folder
```

## Communication Rules (from Company Handbook)
| Rule | Requirement |
|------|-------------|
| Tone | Polite and professional |
| Style | Friendly, helpful, and concise |
| Response Time | Aim to respond within 24 hours |
| Commitments | Never commit to specific dates without approval |
| Security | Never share credentials or sensitive data |

## Reply Templates

### Invoice/Payment Inquiry
```
Dear [Sender Name],

Thank you for your email regarding [invoice/payment subject].

I have received your message and am currently reviewing the details. I will get back to you within 24 hours with an update.

If you have any urgent questions, please don't hesitate to reach out.

Best regards,
[Your Name]
```

### General Question
```
Dear [Sender Name],

Thank you for reaching out regarding [topic].

I appreciate your message and am looking into this matter. I will provide you with a comprehensive response shortly.

Please feel free to contact me if you need any immediate assistance.

Best regards,
[Your Name]
```

### Meeting Request
```
Dear [Sender Name],

Thank you for your meeting request.

I would be happy to schedule a time to discuss [topic]. Please let me know your availability for the coming week, and I will confirm a suitable time.

Looking forward to connecting.

Best regards,
[Your Name]
```

### Information Request
```
Dear [Sender Name],

Thank you for your inquiry about [topic].

I am gathering the information you requested and will send you a complete response within 24 hours.

Should you need anything urgent in the meantime, please let me know.

Best regards,
[Your Name]
```

## Rules
- Always be polite and professional
- Keep replies under 150 words
- Never include passwords or sensitive data
- Always save to Pending_Approval/ - never send directly
- Use clear subject line with "Re:" prefix
- Include proper greeting and sign-off
- Call log-action skill after saving draft
- Do not commit to specific dates without approval

## File Naming Convention
`DRAFT_REPLY_[original_name]_[YYYYMMDD].md`

## Example Output

```markdown
---
type: draft_reply
original_file: FILE_inquiry_20260301.md
to: john.doe@example.com
subject: Re: Product Information Request
created: 2026-03-01T11:30:00
status: pending_approval
---

# Draft Reply

**To:** john.doe@example.com
**Subject:** Re: Product Information Request

Dear John,

Thank you for your interest in our AI Employee Vault system.

I would be happy to provide you with more information about our features and pricing. Our team has prepared a comprehensive overview that I can share with you.

Could we schedule a brief call this week to discuss your specific needs? Please let me know your availability.

Looking forward to connecting.

Best regards,
[Your Name]

---
## How To Approve
Move this file to Approved/ folder - email will be sent automatically

## How To Reject
Move this file to Rejected/ folder
```

## After User Approval
1. User moves file to Approved/ → Send email and log action
2. User moves file to Rejected/ → Discard draft and log action
3. User requests changes → Update draft and save again
