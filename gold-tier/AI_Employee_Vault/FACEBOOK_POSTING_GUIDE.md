# 📘 Facebook Posting - Quick Start Guide

## ✅ What's Ready

| Item | Status | Location |
|------|--------|----------|
| Facebook Post | ✅ Created | `Approved/FACEBOOK_POST_2026-03-09.md` |
| Facebook MCP Server | ✅ Created | `mcp-servers/facebook-mcp/` |
| Facebook Helper Script | ✅ Created | `watcher_scripts/post_facebook.py` |
| Dependencies | ✅ Installed | npm packages installed |

---

## ❌ What You Need To Do

### Step 1: Create .env File

```bash
cd /mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault
cp .env.example .env
```

### Step 2: Get Facebook Credentials

1. **Go to Facebook Graph API Explorer:**
   https://developers.facebook.com/tools/explorer/

2. **Select your app** (or create one)

3. **Get Page Access Token:**
   - Click "Get Token" → "Get Page Access Token"
   - Select your Facebook Page
   - Grant permissions: `pages_manage_posts`, `pages_read_engagement`

4. **Copy these values:**
   - **Page ID** (from your Facebook Page "About" section)
   - **Access Token** (from API Explorer)

### Step 3: Edit .env File

```bash
nano .env
```

Add your credentials:
```bash
FACEBOOK_PAGE_ID=123456789012345
FACEBOOK_ACCESS_TOKEN=EAAxxxxxx...long_token_here
```

Save and close (Ctrl+X, Y, Enter)

### Step 4: Post to Facebook!

```bash
# Run the Facebook poster
cd /mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault
python watcher_scripts/post_facebook.py
```

---

## 🔧 Alternative: Manual Posting

If you don't want to use MCP:

1. **Copy the post content** from:
   `Approved/FACEBOOK_POST_2026-03-09.md`

2. **Go to your Facebook Page**

3. **Paste and post manually**

4. **Move file to Done/:**
   ```bash
   mv Approved/FACEBOOK_POST_2026-03-09.md Done/
   ```

---

## 📊 Post Content Preview

**Message:**
```
🎉 Exciting news! We've just launched our Gold Tier AI Employee system! 🚀

After weeks of development, our autonomous business operations platform is now live...

#AIAutomation #BusinessGrowth #Productivity #Innovation
```

---

## 🛠️ MCP Server Info

**Location:** `mcp-servers/facebook-mcp/`

**Tools Available:**
- `facebook_post` - Post to Facebook Page
- `facebook_get_posts` - Get recent posts
- `facebook_get_insights` - Get page metrics

**Test MCP Server:**
```bash
cd mcp-servers/facebook-mcp
node index.js
```

---

## 📝 Troubleshooting

### "Credentials not configured"
- Make sure `.env` file exists
- Check FACEBOOK_PAGE_ID and FACEBOOK_ACCESS_TOKEN are set

### "Permissions mismatch"
- Regenerate token with `pages_manage_posts` permission
- Use Graph API Explorer to grant permissions

### "Page not found"
- Verify Page ID is correct
- Ensure you're admin of the Page

---

## 🔗 Useful Links

- **Graph API Explorer:** https://developers.facebook.com/tools/explorer/
- **Access Token Tool:** https://developers.facebook.com/tools/access_token/
- **Graph API Docs:** https://developers.facebook.com/docs/graph-api

---

## ✅ Checklist

- [ ] Create `.env` file
- [ ] Get Facebook Page ID
- [ ] Get Page Access Token
- [ ] Add credentials to `.env`
- [ ] Run `python watcher_scripts/post_facebook.py`
- [ ] Verify post on Facebook
- [ ] Move file to Done/

---

**Ready to post!** 🚀
