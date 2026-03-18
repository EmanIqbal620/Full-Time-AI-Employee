# 📷 Instagram Integration Setup Guide

## ✅ Status: MCP Server Built - Needs Connection

---

## 📋 What's Ready

| Component | Status | Location |
|-----------|--------|----------|
| **Instagram MCP Server** | ✅ Built | `mcp-servers/instagram-mcp/` |
| **Instagram Poster Script** | ✅ Built | `watcher_scripts/post_instagram.py` |
| **Instagram Skill** | ✅ Created | `skills/post-instagram/SKILL.md` |
| **Dependencies** | ✅ Installed | npm packages ready |
| **Post Draft** | ✅ Ready | `Pending_Approval/INSTAGRAM_POST_2026-03-09.md` |

---

## 🔑 **Good News: NO New API Needed!**

Instagram uses the **SAME Facebook Graph API**!

You already have:
- ✅ Facebook App (`AI1`)
- ✅ Facebook Page ID
- ✅ Facebook Access Token

**You just need to:**
1. Connect Instagram to Facebook Page
2. Add Instagram permissions to existing app

---

## 📝 **Setup Steps (5 minutes)**

### **Step 1: Convert to Instagram Business (FREE)**

1. Open Instagram app
2. Settings → Account → Switch to Professional Account
3. Choose "Business"
4. Connect to your Facebook Page

### **Step 2: Connect Instagram to Facebook Page**

1. Go to your Facebook Page: https://www.facebook.com/1005346609334031
2. **Settings** → **Instagram**
3. Click **Connect Account**
4. Log in to your Instagram

### **Step 3: Add Instagram Graph API to App**

1. Go to: https://developers.facebook.com/apps/2017491802524075/
2. Click **Add Product**
3. Find **Instagram Graph API**
4. Click **Set Up**

### **Step 4: Add Permissions**

1. Go to **App Review** → **Permissions and Features**
2. Add these permissions:
   - ✅ `instagram_basic`
   - ✅ `instagram_content_publish`

3. Submit for review (or use in development mode)

### **Step 5: Get New Access Token**

1. Go to: https://developers.facebook.com/tools/explorer/
2. Select your app: `AI1`
3. Click **Get Token** → **Get Page Access Token**
4. Select your Page
5. Grant **Instagram permissions**
6. Copy the new token

### **Step 6: Update .env**

```bash
cd /mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault
nano .env
```

Update Facebook token (same token, just with Instagram permissions):
```bash
FACEBOOK_PAGE_ID=1005346609334031
FACEBOOK_ACCESS_TOKEN=your_NEW_token_with_instagram_permissions
```

---

## 🧪 **Test Instagram Integration**

```bash
cd /mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault
python3 watcher_scripts/post_instagram.py
```

**Expected output:**
```
📷 INSTAGRAM POST HELPER
============================================================
✅ Credentials found
📷 Checking Instagram account...
✅ Instagram connected (ID: xxxxxxxx)
📸 Found 1 approved Instagram post(s)
🔄 Posting to Instagram...
✅ POSTED SUCCESSFULLY!
```

---

## 🛠️ **MCP Server Tools**

| Tool | Description |
|------|-------------|
| `instagram_post_image` | Post single image with caption |
| `instagram_post_carousel` | Post 2-10 images (carousel) |
| `instagram_get_media` | Get recent posts |
| `instagram_get_insights` | Get metrics (impressions, reach, etc.) |

---

## 📸 **Posting Requirements**

| Requirement | Details |
|-------------|---------|
| **Image Format** | JPG, PNG |
| **Image Size** | Minimum 1080x1080px |
| **Aspect Ratio** | 1:1 (square), 4:5 (portrait), 1.91:1 (landscape) |
| **Caption Length** | Max 2200 characters |
| **Hashtags** | Max 30 per post |
| **Carousel** | 2-10 images |

---

## 📁 **File Structure**

```
AI_Employee_Vault/
├── mcp-servers/
│   └── instagram-mcp/
│       ├── index.js           # MCP server
│       ├── package.json       # Dependencies
│       └── node_modules/      # Installed packages
├── watcher_scripts/
│   └── post_instagram.py      # Posting script
├── skills/
│   └── post-instagram/
│       └── SKILL.md           # Skill documentation
├── Pending_Approval/
│   └── INSTAGRAM_POST_*.md   # Draft posts
├── Approved/
│   └── INSTAGRAM_POST_*.md   # Ready to post
└── Done/
    └── INSTAGRAM_POST_*.md   # Posted
```

---

## 🎯 **Your Instagram Post (Ready to Post)**

File: `Pending_Approval/INSTAGRAM_POST_2026-03-09.md`

**Caption:**
```
✨ Gold Tier Activated ✨

Our AI Employee just got a major upgrade! 🚀

17 new skills. 5 autonomous watchers. Infinite possibilities.

#AIEmployee #GoldTier #Automation #FutureOfWork
```

**To post:**
1. Move to `Approved/`
2. Run: `python3 watcher_scripts/post_instagram.py`

---

## ⚠️ **Troubleshooting**

| Issue | Solution |
|-------|----------|
| "Instagram not connected" | Connect in Facebook Page Settings |
| "Permissions error" | Add instagram_basic and instagram_content_publish |
| "Invalid token" | Regenerate token with Instagram permissions |
| "Image URL invalid" | Use publicly hosted image (https) |

---

## 🔗 **Useful Links**

- **Instagram Graph API:** https://developers.facebook.com/docs/instagram-api
- **Connect Instagram:** https://www.facebook.com/settings/?tab=instagram_tab
- **Graph API Explorer:** https://developers.facebook.com/tools/explorer/

---

## ✅ **Checklist**

- [ ] Instagram Business Account created
- [ ] Instagram connected to Facebook Page
- [ ] Instagram Graph API added to app
- [ ] Permissions added (instagram_basic, instagram_content_publish)
- [ ] New access token generated
- [ ] Added to .env file
- [ ] Test post successful

---

<div align="center">

**📷 Instagram Integration Ready!**

*Same Facebook API - just needs Instagram connected!*

</div>
