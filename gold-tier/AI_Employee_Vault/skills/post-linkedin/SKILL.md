# Skill: Post LinkedIn

## Purpose
Generate a professional LinkedIn post and route through approval before posting.

## When To Use
When asked to create linkedin post or write social media content.

## Steps To Follow
1. Read Business_Goals.md for context
2. Read Company_Handbook.md for rules
3. Write LinkedIn post 150 to 300 words with 3 to 5 hashtags
4. Use create-approval skill to save to Pending_Approval/
5. Tell user: Post ready in Pending_Approval/ move to Approved/ to publish
6. Call log-action skill after

## Post Output Format
---
type: linkedin_post
platform: linkedin
created: [timestamp]
status: pending_approval
---

# LinkedIn Post Draft

[Post content 150 to 300 words]

#hashtag1 #hashtag2 #hashtag3

---
Move to Approved/ to publish this post
