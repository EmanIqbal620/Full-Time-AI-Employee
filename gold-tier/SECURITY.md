# 🔒 SECURITY ALERT - CRITICAL ACTION REQUIRED

## ⚠️ HARDCODED CREDENTIALS DETECTED

During security review, the following **SENSITIVE CREDENTIALS** were found in your project:

### Files with Exposed Secrets:

| File Path | Tier | Risk Level | Credentials Exposed |
|-----------|------|------------|---------------------|
| `AI_Employee_Vault/watcher_scripts/token.json` | Silver & Gold | 🔴 CRITICAL | Gmail OAuth token, refresh token, client_secret |
| `AI_Employee_Vault/watcher_scripts/credentials.json` | Silver & Gold | 🔴 CRITICAL | Gmail client_id, client_secret |
| `AI_Employee_Vault/mcp-servers/mcp.json` | Silver | 🔴 CRITICAL | GMAIL_APP_PASSWORD, LINKEDIN_PASSWORD |

---

## 🚨 IMMEDIATE ACTIONS REQUIRED

### Step 1: DELETE Compromised Credential Files

Run these commands to delete ALL sensitive files:

```bash
# Bronze Tier
cd bronze-tier
del /s /q "AI_Employee_Vault\watcher_scripts\credentials.json"
del /s /q "AI_Employee_Vault\watcher_scripts\token.json"
del /s /q "AI_Employee_Vault\mcp-servers\mcp.json"
del /s /q "AI_Employee_Vault\mcp-servers\*\config.json"

# Silver Tier
cd ../silver-tier
del /s /q "AI_Employee_Vault\watcher_scripts\credentials.json"
del /s /q "AI_Employee_Vault\watcher_scripts\token.json"
del /s /q "AI_Employee_Vault\mcp-servers\mcp.json"
del /s /q "AI_Employee_Vault\mcp-servers\*\config.json"
del /s /q "AI_Employee_Vault\mcp-servers\*\credentials.json"

# Gold Tier
cd ../gold-tier
del /s /q "AI_Employee_Vault\watcher_scripts\credentials.json"
del /s /q "AI_Employee_Vault\watcher_scripts\token.json"
del /s /q "AI_Employee_Vault\mcp-servers\mcp.json"
del /s /q "AI_Employee_Vault\mcp-servers\*\config.json"
del /s /q "AI_Employee_Vault\mcp-servers\*\credentials.json"
```

### Step 2: REVOKE Compromised Credentials

1. **Gmail/Google Cloud:**
   - Go to: https://console.cloud.google.com/apis/credentials
   - Delete the OAuth client: `your_gmail_oauth_client_id`
   - Create new OAuth credentials
   - Revoke app password: `your_gmail_app_password`

2. **LinkedIn:**
   - Go to: https://www.linkedin.com/developers/apps
   - Revoke API access for your app
   - Change your LinkedIn password: `your_linkedin_password`

### Step 3: Use Environment Variables

Create a `.env` file (NEVER commit to Git) in each tier:

```bash
# Copy the example
cp .env.example .env
```

Edit `.env` with your NEW credentials:

```env
# NEVER commit this file!
GMAIL_CLIENT_ID=your_new_client_id
GMAIL_CLIENT_SECRET=your_new_client_secret
GMAIL_APP_PASSWORD=your_new_app_password
LINKEDIN_PASSWORD=your_new_password
VAULT_PATH=/path/to/your/vault
```

### Step 4: Update MCP Config to Use Variables

Change `mcp.json` from hardcoded values:
```json
{
  "GMAIL_APP_PASSWORD": "your_gmail_app_password"  // ❌ BAD
}
```

To environment variable references:
```json
{
  "GMAIL_APP_PASSWORD": "${GMAIL_APP_PASSWORD}"  // ✅ GOOD
}
```

---

## ✅ What's Been Done

The following `.gitignore` updates have been applied to protect you:

### Updated Files:
- `/bronze-tier/.gitignore`
- `/silver-tier/.gitignore`
- `/gold-tier/.gitignore`
- `/.gitignore` (root level)

### Protected Patterns:
```
.env
credentials.json
token.json
mcp.json
*.key
*.pem
AI_Employee_Vault/watcher_scripts/credentials.json
AI_Employee_Vault/watcher_scripts/token.json
AI_Employee_Vault/mcp-servers/mcp.json
AI_Employee_Vault/mcp-servers/*/config.json
AI_Employee_Vault/mcp-servers/*/credentials.json
AI_Employee_Vault/mcp-servers/*/token.json
```

---

## 📋 Pre-Push Checklist

Before pushing to GitHub, verify:

```bash
# 1. Check what will be committed
git status

# 2. Verify no sensitive files are staged
git diff --cached --name-only

# 3. Search for any remaining secrets
grep -r "GOCSPX" .
grep -r "ya29.a0" .
grep -r "client_secret" . --include="*.json"

# 4. Confirm .gitignore is working
git check-ignore -v credentials.json
git check-ignore -v token.json
git check-ignore -v mcp.json
```

---

## 🔐 Best Practices

1. **Never commit credentials** - Use `.env` files and add to `.gitignore`
2. **Use secret managers** - Consider GitHub Secrets, AWS Secrets Manager, etc.
3. **Rotate regularly** - Change passwords and API keys periodically
4. **Audit commits** - Use tools like `git-secrets` or `truffleHog`
5. **Private repos for sensitive data** - Keep vault data in private repositories

---

## 🛠️ Tools to Scan for Secrets

Install and run these tools before pushing:

```bash
# TruffleHog - scans for secrets
pip install truffleHog
trufflehog .

# Git Secrets
brew install git-secrets
git secrets --install
git secrets --register-aws
git secrets --scan
```

---

## 📞 If You've Already Pushed

If credentials were already pushed to GitHub:

1. **IMMEDIATELY** revoke all exposed credentials
2. Remove from Git history:
   ```bash
   # Install BFG Repo-Cleaner
   # Remove sensitive files from history
   java -jar bfg.jar --delete-files credentials.json
   java -jar bfg.jar --delete-files token.json
   java -jar bfg.jar --delete-files mcp.json
   
   # Force push
   git push --force
   ```
3. Change all passwords
4. Notify affected services if necessary

---

**Last Updated:** 2026-03-18  
**Security Review:** CRITICAL - Action Required
