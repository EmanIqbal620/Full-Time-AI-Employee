# Skill: Post Twitter (X)

## Purpose
Generate a Twitter/X post or thread and route through approval before posting.

## When To Use
When asked to: "create twitter post", "tweet about", "post on X", "twitter thread", or "social media update".

## Steps To Follow
1. Read Business_Goals.md for context on current objectives
2. Read Company_Handbook.md for brand voice and rules
3. Determine if single tweet or thread needed
4. Write content following Twitter best practices
5. Include 2 to 4 relevant hashtags
6. Use create-approval skill to save to Pending_Approval/
7. Tell user: Post ready in Pending_Approval/ move to Approved/ to publish
8. Call log-action skill after

## Post Output Format
Save to Pending_Approval/twitter-post-YYYY-MM-DD.md:

```markdown
---
type: twitter_post
platform: twitter
created: YYYY-MM-DDTHH:MM:SS
status: pending_approval
thread: [true/false]
---

# Twitter/X Post Draft

## Single Tweet
[Content max 280 characters]

#hashtag1 #hashtag2

OR

## Thread
### Tweet 1/3
[Hook - grab attention]

### Tweet 2/3
[Main content/value]

### Tweet 3/3
[CTA or conclusion]

#hashtag1 #hashtag2 #hashtag3

---
Move to Approved/ to publish this post
```

## Content Guidelines

### Character Limits
| Element | Limit |
|---------|-------|
| Single Tweet | 280 characters |
| Thread | Unlimited (multiple tweets) |
| Hashtags | 2-4 recommended |

### Best Practices
| Element | Recommendation |
|---------|----------------|
| Hook | First tweet must grab attention |
| Length | Shorter tweets perform better |
| Hashtags | 2-4 relevant tags |
| Thread | 3-7 tweets optimal |
| Timing | Consider peak hours |

### Thread Structure
```
1/ Hook - Surprising stat, question, or bold statement
2/ Context - Set up the problem or topic
3/ Value - Main insight, tip, or story
4/ Example - Concrete illustration
5/ CTA - Call to action or conclusion
```

## Rules
- Never post without approval
- Respect 280 character limit per tweet
- Follow Company_Handbook.md brand guidelines
- Use threads for longer content
- Always route through create-approval
- Consider visual content (GIFs, images)

## Integration with Other Skills
- Call create-approval to save draft
- Call log-action after creating post
- Coordinate with post-linkedin and post-facebook for campaigns

## Example Usage
"Tweet about our product launch" → Generates Pending_Approval/twitter-post-2026-03-09.md
