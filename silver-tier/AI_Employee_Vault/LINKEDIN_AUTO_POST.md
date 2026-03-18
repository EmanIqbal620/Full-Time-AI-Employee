# 📱 LinkedIn Auto-Post Guide

## ⚡ Quick Start

### Step 1: Create LinkedIn Post Draft

**Tell Qwen:**
```
Create a LinkedIn post about my AI Employee Silver Tier project
```

**Or manually create:**
```bash
cat > /mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault/Pending_Approval/LINKEDIN_POST_demo_20260303.md << 'EOF'
---
type: linkedin_post
created: 2026-03-03T21:30:00
status: pending_approval
platform: linkedin
---

# LinkedIn Post Draft

🚀 Excited to share my AI Employee Silver Tier project!

I've built an intelligent automation system that:
• Reads and replies to emails automatically
• Processes files and tasks autonomously
• Posts to LinkedIn with approval
• Logs all activities for audit trails

Key achievements:
✅ 10 custom skills created
✅ 3 MCP servers (Email, LinkedIn, Filesystem)
✅ Gmail integration working
✅ Security-first design (no API keys needed)
✅ Production-ready automation

This is the future of work - AI + human collaboration! 🤖

#AI #Automation #Productivity #Innovation #MachineLearning

---
Move to Approved/ to publish
EOF
```

---

### Step 2: Review the Draft

**View the draft:**
```bash
cat /mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault/Pending_Approval/LINKEDIN_POST_demo_20260303.md
```

**Edit if needed:**
```bash
nano /mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault/Pending_Approval/LINKEDIN_POST_demo_20260303.md
```

---

### Step 3: Approve the Post

**Move to Approved folder:**
```bash
mv /mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault/Pending_Approval/LINKEDIN_POST_demo_20260303.md \
   /mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault/Approved/
```

---

### Step 4: Run LinkedIn Poster

**Option A: Manual (Recommended for first time)**
```bash
cd /mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault/watcher_scripts
source .venv/bin/activate
python linkedin_poster.py
```

**What happens:**
1. Browser opens
2. Goes to LinkedIn login
3. Auto-fills your credentials
4. Navigates to post creation
5. Types your content
6. Clicks Post
7. Takes screenshots at each step

**⚠️ First time:** You may need to complete 2FA manually

---

**Option B: Auto (Background service)**
```bash
cd /mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault/watcher_scripts
source .venv/bin/activate
python linkedin_poster.py --fork
```

---

### Step 5: Check Result

**View log:**
```bash
tail -5 /mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault/Logs/activity_log.md | grep LinkedIn
```

**Check screenshots:**
```bash
ls -la /tmp/linkedin_*.png
```

**View screenshots:**
```bash
# Open any screenshot
eog /tmp/linkedin_after_post.png  # or use any image viewer
```

---

## 📊 Complete Workflow

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Qwen creates draft → Pending_Approval/                   │
│                                                             │
│ 2. You review draft                                         │
│                                                             │
│ 3. You move to Approved/                                    │
│                                                             │
│ 4. Run: python linkedin_poster.py                          │
│                                                             │
│ 5. Browser opens → Auto-login → Posts content              │
│                                                             │
│ 6. File moves to Done/ + Logged                            │
│                                                             │
│ 7. Check your LinkedIn profile! ✅                         │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔧 Troubleshooting

| Issue | Solution |
|-------|----------|
| LinkedIn shows CAPTCHA | Solve manually in browser, then continue |
| 2FA required | Enter code from your phone |
| Login fails | Check credentials in .env |
| Post button not found | LinkedIn UI changed - update selectors in script |
| Browser doesn't open | Set `PLAYWRIGHT_HEADLESS=false` in .env |

---

## 📸 For Team Demo

**Best practices:**
1. **Run in visible mode** (not headless) so team can see automation
2. **Prepare draft beforehand** - don't create live during demo
3. **Test once before demo** - ensure credentials work
4. **Show screenshots** - `/tmp/linkedin_*.png` prove it worked
5. **Have backup** - Manual post option ready

**Demo script:**
```bash
# 1. Show dashboard
cat /mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault/TEAM_DASHBOARD.md

# 2. Show pending post
cat /mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault/Pending_Approval/LINKEDIN_POST_*.md

# 3. Approve it
mv Pending_Approval/LINKEDIN_POST_*.md Approved/

# 4. Run poster
python linkedin_poster.py

# 5. Show result
tail -3 ../Logs/activity_log.md

# 6. Show LinkedIn profile in browser
# https://linkedin.com/in/yourprofile
```

---

## ⚠️ Important Notes

1. **LinkedIn ToS**: Automation may violate LinkedIn Terms of Service
2. **Account risk**: Use at your own risk
3. **Rate limiting**: Don't post too frequently (max 1-2 posts/day)
4. **Security**: Never commit .env with passwords to git
5. **Manual alternative**: Copy draft and post manually (safer)

---

<div align="center">

**LinkedIn Auto-Post Ready!** 🚀

*Test before team demo!*

</div>
