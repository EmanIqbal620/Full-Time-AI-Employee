# Skill: Post Instagram

## Purpose
Post images and carousels to Instagram using Facebook Graph API (Instagram is owned by Facebook).

## When To Use
When asked to: "post to instagram", "instagram post", "share on instagram", "instagram story".

## Prerequisites
- Instagram Business Account (free to switch from personal)
- Instagram connected to Facebook Page
- Facebook Access Token with Instagram permissions
- Instagram Graph API added to Facebook App

## Steps To Follow
1. Check Instagram connection in Facebook Page Settings
2. Read Approved/ for Instagram posts
3. Use Instagram MCP or post_instagram.py to publish
4. Move posted files to Done/
5. Log action and update dashboard

## Instagram Post Format
Save to Approved/INSTAGRAM_YYYY-MM-DD.md:

```markdown
---
type: instagram_post
platform: instagram
created: YYYY-MM-DDTHH:MM:SS
status: approved
---

# Caption Text

✨ Engaging content here!

Hashtags work great too! 🚀

#YourHashtags #GoldTier #AI

---
## Visual
- Image URL or description
---
```

## MCP Integration
Use Instagram MCP tools:
- `instagram_post_image` - Post single image
- `instagram_post_carousel` - Post 2-10 images
- `instagram_get_media` - Get recent posts
- `instagram_get_insights` - Get metrics

## Rules
- Instagram requires image URL (hosted online)
- Captions can be up to 2200 characters
- Hashtags are important for reach
- Carousels: 2-10 images
- Stories require different API

## Integration with Other Skills
- Call log-action after posting
- Call update-dashboard with new post
- Call cross-post for multi-platform sharing

## Example Usage
"Post this announcement to Instagram" → Uses Instagram MCP to publish with image

## Setup Required
1. Connect Instagram to Facebook Page
2. Add Instagram Graph API to Facebook App
3. Get token with instagram_basic and instagram_content_publish
4. Test with: python watcher_scripts/post_instagram.py
