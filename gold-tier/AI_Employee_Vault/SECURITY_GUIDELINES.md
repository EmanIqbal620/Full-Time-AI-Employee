# 🔐 Security Guidelines - AI Employee Vault

## ⚠️ CRITICAL: NEVER COMMIT THESE FILES TO GITHUB

### Files That Must Stay Private

#### 1. **Environment Files (.env)**
```
.env
.env.local
.env.production
*.env
```
**Why:** Contains ALL your API keys, passwords, and tokens

#### 2. **OAuth Credentials**
```
credentials.json
token.json
token.pickle
service-account.json
oauth-credentials.json
```
**Why:** Grants access to your Google/Facebook/LinkedIn accounts

#### 3. **Private Keys & Certificates**
```
*.p12
*.pem
*.key
secrets.json
secrets.yaml
config.private.json
*.private
```
**Why:** Private cryptographic keys

#### 4. **Log Files (May Contain Sensitive Data)**
```
Logs/*.log
Logs/gmail_processed.log
Logs/ralph-loop-status.md
watcher_scripts/.pids/*.pid
*.pid
```
**Why:** May contain email addresses, personal data, API responses

---

## ✅ SAFE TO COMMIT

### Files You SHOULD Push to GitHub

- ✅ Source code (`.py`, `.js`, `.md`)
- ✅ Configuration templates (`.env.example`)
- ✅ Documentation (`.md` files)
- ✅ Docker files (`docker-compose.yml`, `Dockerfile`)
- ✅ Package files (`package.json`, `requirements.txt`)
- ✅ Skill definitions (`skills/*/SKILL.md`)
- ✅ Architecture diagrams
- ✅ README files

---

## 🔧 BEFORE PUSHING TO GITHUB

### 1. Check What Will Be Committed
```bash
cd /mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault
git status
```

### 2. Verify .env is Ignored
```bash
git check-ignore .env
# Should output: .env
```

### 3. Check for Accidentally Staged Secrets
```bash
git diff --cached
# Look for any API keys, tokens, or passwords
```

### 4. Scan for Exposed Secrets
```bash
# Search for common secret patterns
grep -r "EAAREl1jdDX8BQ" . --include="*.md" --include="*.py" --include="*.js"
grep -r "TWITTER_API_KEY=" . --include="*.md"
grep -r "password=" . --include="*.md" --include="*.txt"
```

---

## 🛡️ BEST PRACTICES

### 1. Use .env.example
- Keep `.env.example` in Git with placeholder values
- Never commit actual `.env` file
- Team members copy `.env.example` to `.env` and fill in their own credentials

### 2. Redact Credentials in Documentation
- ❌ BAD: `GMAIL_APP_PASSWORD=***********`
- ✅ GOOD: `GMAIL_APP_PASSWORD=your_app_password` or `GMAIL_APP_PASSWORD=********`

### 3. Use Environment Variables
```bash
# In your code, use:
import os
api_key = os.environ.get('TWITTER_API_KEY')

# NOT:
api_key = "actual_key_here"  # NEVER DO THIS
```

### 4. Rotate Compromised Keys
If you accidentally commit secrets:
1. **IMMEDIATELY** revoke/regenerate the compromised key
2. Update your `.env` file
3. Remove the secret from Git history (use `git filter-branch` or BFG Repo-Cleaner)
4. Push the cleaned history

---

## 📋 PRE-PUSH CHECKLIST

Before running `git push`, verify:

- [ ] `.env` file is NOT staged
- [ ] No API keys in markdown files
- [ ] No passwords in documentation
- [ ] Log files are NOT included
- [ ] `credentials.json` is NOT included
- [ ] `token.json` is NOT included
- [ ] Ran `git status` and reviewed all changes
- [ ] Ran secret scan (grep commands above)

---

## 🚨 IF YOU ACCIDENTALLY COMMIT SECRETS

### Immediate Actions:

1. **Revoke the compromised key IMMEDIATELY**
   - Twitter: https://developer.twitter.com/en/portal/projects-and-apps
   - Facebook: https://developers.facebook.com/apps/
   - Google: https://console.cloud.google.com/apis/credentials
   - LinkedIn: https://www.linkedin.com/developers/apps

2. **Generate new credentials** and update your `.env`

3. **Remove secret from Git history:**
   ```bash
   # Using BFG Repo-Cleaner (recommended)
   bfg --delete-files .env
   
   # Or using git filter-branch
   git filter-branch --force --index-filter \
     "git rm --cached --ignore-unmatch .env" \
     --prune-empty --tag-name-filter cat -- --all
   ```

4. **Force push cleaned history:**
   ```bash
   git push origin --force --all
   ```

5. **Update .gitignore** to prevent future accidents

---

## 🔍 AUTOMATED SECRET SCANNING

### Install GitLeaks (Recommended)
```bash
# Install
brew install gitleaks  # macOS
# or download from: https://github.com/gitleaks/gitleaks

# Scan repository
gitleaks detect --source . -v
```

### GitHub Secret Scanning
If this is a public GitHub repo:
- GitHub automatically scans for secrets
- You'll get alerts if secrets are detected
- For private repos, enable GitHub Advanced Security

---

## 📁 PROJECT-SPECIFIC SENSITIVE FILES

### This Project's Sensitive Files:
| File | Contains | Status |
|------|----------|--------|
| `.env` | ALL credentials | ✅ GitIgnored |
| `credentials.json` | Google OAuth | ✅ GitIgnored |
| `token.json` | Google OAuth token | ✅ GitIgnored |
| `Logs/gmail_processed.log` | Email IDs | ✅ GitIgnored |
| `watcher_scripts/.pids/*.pid` | Process IDs | ✅ GitIgnored |

### This Project's Safe Files:
| File | Contains | Status |
|------|----------|--------|
| `.env.example` | Placeholder values | ✅ Safe to commit |
| `README.md` | Documentation | ✅ Safe to commit |
| `ARCHITECTURE.md` | System design | ✅ Safe to commit |
| `skills/*/SKILL.md` | Skill definitions | ✅ Safe to commit |
| `docker-compose.yml` | Docker config | ✅ Safe to commit |

---

## 🔗 RESOURCES

- [GitHub Secret Scanning](https://docs.github.com/en/code-security/secret-scanning)
- [GitLeaks Documentation](https://github.com/gitleaks/gitleaks)
- [BFG Repo-Cleaner](https://rtyley.github.io/bfg-repo-cleaner/)
- [OWASP Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

---

<div align="center">

**🔐 SECURITY FIRST!**

*Never commit credentials. Always use .env.example pattern.*

**When in doubt, leave it out!**

</div>
