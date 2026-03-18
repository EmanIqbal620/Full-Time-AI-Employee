# 🚀 LinkedIn API Quick Start

## 3-Minute Setup

### 1️⃣ Get Credentials (3 min)
1. Go to: https://www.linkedin.com/developers/
2. Create app (need Company Page first)
3. Copy **Client ID** and **Client Secret**

### 2️⃣ Add to .env (1 min)
Edit: `AI_Employee_Vault/watcher_scripts/.env`

```env
LINKEDIN_CLIENT_ID=your_client_id
LINKEDIN_CLIENT_SECRET=your_client_secret
```

### 3️⃣ Get Token (2 min)
```bash
python3 AI_Employee_Vault/watcher_scripts/linkedin_oauth.py
```
→ Click "Allow" in browser

### 4️⃣ Post (1 min)
```bash
python3 AI_Employee_Vault/watcher_scripts/linkedin_api_poster.py
```

---

## Commands Reference

| Command | Purpose |
|---------|---------|
| `python3 linkedin_oauth.py` | Get/refresh access token |
| `python3 linkedin_api_poster.py` | Post all approved LinkedIn posts |
| `python3 linkedin_poster.py` | Browser automation (fallback) |

---

## File Locations

- **Setup Guide:** `LINKEDIN_API_SETUP.md`
- **Approved Posts:** `AI_Employee_Vault/Approved/LINKEDIN_POST_*.md`
- **Activity Log:** `AI_Employee_Vault/Logs/activity_log.md`
- **Environment:** `AI_Employee_Vault/watcher_scripts/.env`

---

## Using with Qwen

Just ask Qwen:
```
Post this to LinkedIn
```

Qwen will use the MCP server → API poster → LinkedIn API

---

## Token Expiry

- **Valid for:** 60 days
- **Refresh:** Run `linkedin_oauth.py` again
- **Reminder:** Set calendar alert every 45 days

---

## Need Help?

See full guide: `LINKEDIN_API_SETUP.md`
