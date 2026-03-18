# 🐦 Twitter/X Integration Setup Guide

## ✅ Status: MCP Server Ready - Needs Credentials

---

## 📋 What's Ready

| Component | Status | Location |
|-----------|--------|----------|
| **Twitter MCP Server** | ✅ Built | `mcp-servers/twitter-mcp/` |
| **Twitter Poster Script** | ✅ Built | `watcher_scripts/post_twitter.py` |
| **Dependencies** | ✅ Installed | `node_modules/` present |
| **Skills** | ✅ Available | `skills/post-twitter/` |

---

## 🔑 **What You Need To Do**

### **Step 1: Get Twitter API Credentials**

1. **Go to Twitter Developer Portal:**
   https://developer.twitter.com/

2. **Create a Project:**
   - Click "Create Project"
   - Give it a name (e.g., "AI Employee")
   - Describe your use case: "Auto-posting business updates"

3. **Create an App:**
   - Select your project
   - Click "Create App"
   - Give it a name (e.g., "AI Employee Bot")

4. **Get Your Keys:**
   - Go to your App → "Keys and Tokens"
   - Generate these:
     - ✅ API Key (Consumer Key)
     - ✅ API Key Secret (Consumer Secret)
     - ✅ Access Token
     - ✅ Access Token Secret

### **Step 2: Add to .env File**

Edit `/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault/.env`:

```bash
TWITTER_API_KEY=your_actual_api_key_here
TWITTER_API_SECRET=your_actual_api_secret_here
TWITTER_ACCESS_TOKEN=your_actual_access_token_here
TWITTER_ACCESS_SECRET=your_actual_access_secret_here
```

### **Step 3: Test Twitter Posting**

```bash
cd /mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault
python3 watcher_scripts/post_twitter.py
```

---

## 🛠️ **MCP Server Tools**

| Tool | Description |
|------|-------------|
| `twitter_post` | Post a tweet (max 280 chars) |
| `twitter_get_timeline` | Get recent tweets |
| `twitter_get_tweet` | Get specific tweet by ID |
| `twitter_delete_tweet` | Delete a tweet |

---

## 📝 **Create a Twitter Post**

### **Option 1: Manual**

1. Create file in `Pending_Approval/`:
   ```bash
   nano Pending_Approval/TWITTER_POST_2026-03-15.md
   ```

2. Add content:
   ```markdown
   ---
   type: twitter_post
   platform: twitter
   created: 2026-03-15T13:40:00
   ---

   🚀 Exciting news about our business!

   #Innovation #Business

   ---
   Move to Approved/ to publish
   ```

3. Move to `Approved/` when ready

### **Option 2: Ask Qwen**

"Create a Twitter post about our Gold Tier launch"

---

## 🧪 **Test Script**

```bash
# Test Twitter MCP Server
cd mcp-servers/twitter-mcp
node index.js
```

---

## 📁 **File Structure**

```
AI_Employee_Vault/
├── mcp-servers/
│   └── twitter-mcp/
│       ├── index.js           # MCP server
│       ├── package.json       # Dependencies
│       └── node_modules/      # Installed packages
├── watcher_scripts/
│   └── post_twitter.py       # Posting script
├── Pending_Approval/
│   └── TWITTER_POST_*.md    # Draft posts
├── Approved/
│   └── TWITTER_POST_*.md    # Ready to post
└── Done/
    └── TWITTER_POST_*.md    # Posted tweets
```

---

## ⚠️ **Important Notes**

1. **Tweet Length:** Max 280 characters
2. **Rate Limits:** Twitter has API rate limits
3. **Credentials:** Never commit .env to Git
4. **Token Expiry:** Some tokens expire - regenerate if needed

---

## 🔗 **Useful Links**

- **Developer Portal:** https://developer.twitter.com/
- **API Docs:** https://developer.twitter.com/en/docs
- **Rate Limits:** https://developer.twitter.com/en/docs/twitter-api/rate-limits

---

## ✅ **Checklist**

- [ ] Created Twitter Developer account
- [ ] Created Project and App
- [ ] Generated API keys and tokens
- [ ] Added credentials to .env
- [ ] Tested with post_twitter.py
- [ ] Posted first tweet

---

<div align="center">

**🐦 Twitter Integration Ready!**

*Add credentials and start posting!*

</div>
