# 🔐 LinkedIn API Setup Guide

## Overview

This guide shows you how to set up LinkedIn API authentication so Qwen can post to LinkedIn automatically using OAuth 2.0 tokens.

**Benefits:**
- ✅ **100% Reliable** - No browser automation issues
- ✅ **Free Forever** - LinkedIn API is free for organic posts
- ✅ **Fast** - Direct API calls (2 seconds vs 2 minutes)
- ✅ **Official** - Uses LinkedIn's official API

---

## 📋 Step-by-Step Setup

### **Step 1: Create LinkedIn Company Page** (5 minutes)

LinkedIn requires a Company Page to create a developer app.

1. Go to: https://www.linkedin.com/company/setup/
2. Fill in the details:
   ```
   Company Name: AI Employee (or your name/business)
   Page URL: linkedin.com/company/ai-employee
   Website: https://github.com/yourusername (any URL works)
   Industry: Software Development
   Company Size: 1 employee
   ```
3. Click **Create page**
4. ✅ Done! You now have a Company Page

---

### **Step 2: Create LinkedIn Developer App** (5 minutes)

1. Go to: https://www.linkedin.com/developers/
2. Sign in with your LinkedIn account (`your_email@gmail.com`)
3. Click **Create app** (top right)
4. Select your Company Page from dropdown
5. Fill in app details:
   ```
   App Name: AI Employee Poster
   App ID: (auto-generated, copy this!)
   ```
6. Click **Create app**
7. **Verify your identity:**
   - Add your phone number
   - Enter the verification code sent to you

---

### **Step 3: Get API Credentials** (2 minutes)

1. In your app dashboard, click **Auth** tab (left sidebar)
2. **Client ID:** Already generated - copy it!
3. **Client Secret:** Click **Generate** → copy it!
4. **Redirect URL:** Add `http://localhost:8080`
5. Click **Save**

**Save these securely:**
```
Client ID: xxxxxxxxxxxx
Client Secret: xxxxxxxxxxxx
```

---

### **Step 4: Enable API Products** (2 minutes)

1. Click **Products** tab (left sidebar)
2. Request access to:
   - ✅ **Share on LinkedIn**
   - ✅ **Sign In with LinkedIn using OpenID Connect**
3. Click **Request access** for each
4. ✅ Usually auto-approved instantly!

---

### **Step 5: Verify Permissions** (1 minute)

1. Click **Permissions** tab
2. Ensure these are enabled:
   - ✅ `w_member_social` (Post on behalf of member)
   - ✅ `r_basicprofile` (Read basic profile)

---

### **Step 6: Add Credentials to .env** (1 minute)

Edit this file:
```
/mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault/watcher_scripts/.env
```

Add these lines:
```env
# LinkedIn API Credentials
LINKEDIN_CLIENT_ID=your_actual_client_id_here
LINKEDIN_CLIENT_SECRET=your_actual_client_secret_here
```

---

### **Step 7: Get OAuth 2.0 Access Token** (2 minutes)

Run the OAuth script:

```bash
cd /mnt/d/hackathons/hackathon-0/silver-tier
python3 AI_Employee_Vault/watcher_scripts/linkedin_oauth.py
```

**What happens:**
1. Browser opens LinkedIn authorization page
2. Click **Allow** to grant permissions
3. Script receives authorization code
4. Script exchanges code for access token
5. Token saved to `.env` file automatically

**Expected output:**
```
🔐 LinkedIn OAuth 2.0 Token Generator
==================================================

🌐 Opening LinkedIn authorization page...
URL: https://www.linkedin.com/oauth/v2/authorization?...

⏳ Waiting for you to authorize...
👉 Click 'Allow' on the LinkedIn page

✅ Authorization code received!

🔄 Exchanging code for access token...

✅ Access Token Received!
⏰ Expires in: 5184000 seconds (60 days)

👤 Getting your LinkedIn profile URN...
✅ Person URN: urn:li:person:AbCdEfG123

💾 Saving credentials to .env file...

✅ Saved to: /path/to/.env

==================================================
🎉 Setup Complete!
==================================================
```

---

### **Step 8: Test Posting** (1 minute)

Run the API poster:

```bash
python3 AI_Employee_Vault/watcher_scripts/linkedin_api_poster.py
```

**Expected output:**
```
============================================================
LinkedIn API Poster
============================================================
Vault Path: /mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault
Access Token: ✅ Set
Person URN: urn:li:person:AbCdEfG123

Found 1 approved post(s)

📄 Processing: LINKEDIN_POST_20260303.md
📤 Posting to LinkedIn API...
   Author: AbCdEfG123
   Text length: 850 characters
✅ Post successful!
   Post URN: urn:li:share:7123456789012345678
✅ Moved to Done/: .../Done/LINKEDIN_POST_20260303.md

============================================================
Done!
============================================================
```

**Check your LinkedIn:** https://www.linkedin.com/feed/
Your post should be live! 🎉

---

## 🔧 Using with Qwen MCP

Once set up, Qwen can post to LinkedIn using the MCP server.

**In your Qwen chat:**
```
Please post this to LinkedIn using the MCP server
```

Qwen will use the `post_linkedin` tool which calls the API poster script.

---

## 🔄 Token Refresh

Access tokens expire after **60 days**.

**To refresh:**
```bash
python3 AI_Employee_Vault/watcher_scripts/linkedin_oauth.py
```

This will get a new token and update your `.env` file automatically.

**Pro tip:** Set a calendar reminder every 45 days to refresh!

---

## 📁 File Structure

```
AI_Employee_Vault/
├── watcher_scripts/
│   ├── .env                          # Your credentials (DO NOT SHARE!)
│   ├── .env.example                  # Template
│   ├── linkedin_oauth.py             # OAuth token generator
│   └── linkedin_api_poster.py        # API-based poster
├── mcp-servers/
│   └── linkedin-mcp/
│       └── index.js                  # MCP server (uses API poster)
├── Approved/
│   └── LINKEDIN_POST_*.md           # Posts ready to publish
└── Done/
    └── LINKEDIN_POST_*.md           # Published posts
```

---

## ❓ Troubleshooting

### "Client ID/Secret not found"
- Make sure you added them to `.env` file
- Check for typos (no spaces around `=`)

### "Authorization failed"
- Make sure your app has `w_member_social` permission
- Try clearing browser cache and re-authorizing

### "Token expired"
- Run `linkedin_oauth.py` again to get new token

### "Post failed with 403 error"
- Your app may need LinkedIn approval
- Check app status in Developer Portal

### "Company Page required"
- You must create a Company Page before creating an app
- Follow Step 1 above

---

## 🔒 Security Best Practices

1. **Never commit `.env` to Git** - it's in `.gitignore` already
2. **Don't share your Client Secret** - treat it like a password
3. **Use HTTPS** in production (not needed for localhost)
4. **Rotate tokens** if compromised

---

## 📚 Resources

- LinkedIn Developer Docs: https://learn.microsoft.com/en-us/linkedin/
- Posts API: https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api
- OAuth 2.0 Guide: https://learn.microsoft.com/en-us/linkedin/shared/authentication/authentication

---

## ✅ Quick Checklist

- [ ] Created LinkedIn Company Page
- [ ] Created Developer App
- [ ] Copied Client ID and Client Secret
- [ ] Added Redirect URL: `http://localhost:8080`
- [ ] Enabled "Share on LinkedIn" product
- [ ] Got `w_member_social` permission
- [ ] Added credentials to `.env`
- [ ] Ran `linkedin_oauth.py` successfully
- [ ] Tested with `linkedin_api_poster.py`
- [ ] Post appeared on LinkedIn!

**🎉 Congratulations! You're all set up!**
