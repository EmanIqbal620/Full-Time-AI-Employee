# Facebook MCP - Setup Guide

## Overview

Facebook MCP server enables posting to your Facebook Page via the Graph API.

---

## Prerequisites

1. **Facebook Page** - You must admin a Facebook Page
2. **Facebook Developer Account** - https://developers.facebook.com
3. **Facebook App** - Created in Developer Dashboard

---

## Step 1: Create Facebook App

1. Go to https://developers.facebook.com
2. Click **"Create App"**
3. Select **"Business"** app type
4. Fill in app details:
   - App Name: `AI Employee Vault`
   - Contact Email: your email
5. Click **"Create App"**

---

## Step 2: Get Page Access Token

1. Go to **Graph API Explorer**: https://developers.facebook.com/tools/explorer/
2. Select your app from dropdown
3. Click **"Get Token"** → **"Get Page Access Token"**
4. Select your Facebook Page
5. Grant these permissions:
   - `pages_manage_posts` - Create posts
   - `pages_read_engagement` - Read post insights
   - `pages_show_list` - List pages

6. Copy the **Access Token**

---

## Step 3: Get Page ID

1. Go to your Facebook Page
2. Click **"About"**
3. Find **Page ID** (or use Graph API Explorer)
4. Copy the **Page ID**

---

## Step 4: Configure Environment

Create `.env` file in project root:

```bash
# Facebook Configuration
FACEBOOK_PAGE_ID=your_page_id_here
FACEBOOK_ACCESS_TOKEN=your_access_token_here
```

**Example:**
```bash
FACEBOOK_PAGE_ID=123456789012345
FACEBOOK_ACCESS_TOKEN=EAAxxxxxx...long_token_here
```

---

## Step 5: Install Dependencies

```bash
cd mcp-servers/facebook-mcp
npm install
```

---

## Step 6: Test Facebook MCP

```bash
# Test the server
cd mcp-servers/facebook-mcp
node index.js
```

---

## MCP Tools Available

| Tool | Description |
|------|-------------|
| `facebook_post` | Post message to Facebook Page |
| `facebook_get_posts` | Get recent posts from Page |
| `facebook_get_insights` | Get page metrics/insights |
| `facebook_delete_post` | Delete a post |

---

## Usage Example

### Post to Facebook

```javascript
// Via MCP client
const result = mcp.call_tool("facebook", "facebook_post", {
  message: "Hello from AI Employee! 🚀",
  link: "https://yourwebsite.com"
});
```

### Get Recent Posts

```javascript
const posts = mcp.call_tool("facebook", "facebook_get_posts", {
  limit: 5
});
```

---

## Token Expiration

**Important:** Page Access Tokens from Graph API Explorer expire in ~60 days.

For long-term access:
1. Generate a **Long-Lived Token** (60 days)
2. Or use a **System User Token** (never expires)

### Extend Token (60 days)

1. Go to **Access Token Tool**: https://developers.facebook.com/tools/access_token/
2. Select your token
3. Click **"Extend Access Token"**

---

## Troubleshooting

### Error: "Unsupported get request"
- Check Page ID is correct
- Ensure token has `pages_show_list` permission

### Error: "Permissions mismatch"
- Regenerate token with correct permissions
- Use `pages_manage_posts` for posting

### Error: "Page not found"
- Verify you're admin of the Page
- Check Page ID format

---

## Security Notes

⚠️ **NEVER commit `.env` to version control!**

⚠️ **Keep your Access Token secret!**

⚠️ **Regenerate token if compromised!**

---

## Links

- Graph API Docs: https://developers.facebook.com/docs/graph-api
- Page Access Tokens: https://developers.facebook.com/docs/pages/access-tokens
- API Explorer: https://developers.facebook.com/tools/explorer/
