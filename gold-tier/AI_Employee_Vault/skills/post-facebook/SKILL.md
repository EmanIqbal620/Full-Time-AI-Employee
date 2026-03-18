# Skill: Post Facebook

## Purpose
Generate a professional Facebook post and route through approval before posting.

## When To Use
When asked to: "create facebook post", "post on facebook", "write facebook content", or "social media update".

## Steps To Follow
1. Read Business_Goals.md for context on current objectives
2. Read Company_Handbook.md for brand voice and rules
3. Write Facebook post 100 to 250 words with engaging tone
4. Include 3 to 5 relevant hashtags
5. Add call-to-action if appropriate
6. Use create-approval skill to save to Pending_Approval/
7. Tell user: Post ready in Pending_Approval/ move to Approved/ to publish
8. Call log-action skill after

## Post Output Format
Save to Pending_Approval/facebook-post-YYYY-MM-DD.md:

```markdown
---
type: facebook_post
platform: facebook
created: YYYY-MM-DDTHH:MM:SS
status: pending_approval
---

# Facebook Post Draft

[Post content 100-250 words]

[Optional: Image/Video suggestion]

#hashtag1 #hashtag2 #hashtag3 #hashtag4 #hashtag5

---
Move to Approved/ to publish this post
```

## Content Guidelines

### Tone
- Friendly and conversational
- Professional but approachable
- Engaging and shareable

### Best Practices
| Element | Recommendation |
|---------|----------------|
| Length | 100-250 words optimal |
| Hashtags | 3-5 relevant tags |
| CTA | Include when relevant |
| Visuals | Suggest image/video if applicable |
| Emojis | Use sparingly (1-3 max) |

### Post Types
| Type | When to Use |
|------|-------------|
| Announcement | New products, milestones |
| Engagement | Questions, polls, discussions |
| Educational | Tips, how-tos, insights |
| Promotional | Offers, events, launches |

## Rules
- Never post without approval
- Follow Company_Handbook.md brand guidelines
- Avoid controversial topics
- Include relevant hashtags for reach
- Suggest visual content when appropriate
- Always route through create-approval

## Integration with Other Skills
- Call create-approval to save draft
- Call log-action after creating post
- Reference post-linkedin skill for cross-platform strategy

## Example Usage
"Create a facebook post about our new service" → Generates Pending_Approval/facebook-post-2026-03-09.md
